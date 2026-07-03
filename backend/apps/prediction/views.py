import os
import re
import json
import numpy as np
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status

from apps.prediction.serializers import PredictionInputSerializer
from apps.resumes.models import Resume
from apps.prediction.services.train_model import NPMultiOutputNN


class ModelLoader:
    _model = None
    _metadata = None

    @classmethod
    def get_model_and_metadata(cls):
        if cls._model is None or cls._metadata is None:
            prediction_app_dir = os.path.dirname(os.path.abspath(__file__))
            resources_dir = os.path.join(prediction_app_dir, "resources")
            weights_path = os.path.join(resources_dir, "career_model_weights.json")
            metadata_path = os.path.join(resources_dir, "metadata.json")

            if not os.path.exists(weights_path) or not os.path.exists(metadata_path):
                raise FileNotFoundError(
                    "Trained model files are missing. Please ensure train_model.py has been run."
                )

            # Load metadata
            with open(metadata_path, "r") as f:
                metadata = json.load(f)

            # Load NumPy Neural Network weights
            nn = NPMultiOutputNN(
                input_dim=len(metadata["feature_columns"]),
                hidden1=64,
                hidden2=32,
                num_roles=len(metadata["roles"]),
            )
            nn.load_weights(weights_path)

            cls._model = nn
            cls._metadata = metadata

        return cls._model, cls._metadata


class PredictionView(APIView):
    """Predict employability score, suitable job role, and salary range."""

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        """Pre-populate prediction inputs based on user's latest resume."""
        resume = Resume.objects.filter(user=request.user).first()

        if not resume:
            return Response(
                {
                    "cgpa": 7.5,
                    "skills": 0,
                    "projects": 0,
                    "internship": 0,
                    "certifications": 0,
                    "dsa": 5,
                    "communication": 5,
                    "resume_id": None,
                    "resume_title": None,
                },
                status=status.HTTP_200_OK,
            )

        # Parse count of skills and projects
        skills_count = len(resume.skills or [])
        projects_count = len(resume.projects or [])

        # Detect internships
        has_internship = 0
        exp_text = " ".join(resume.experience or []).lower()
        if "intern" in exp_text or "internship" in exp_text:
            has_internship = 1

        # Simple regex search for CGPA
        cgpa = 7.5
        cgpa_matches = re.findall(
            r"\b(cgpa|gpa|percentage|pointer|sgpa)\b[:\s\-]*([0-9.]+)",
            resume.extracted_text,
            re.IGNORECASE,
        )
        if cgpa_matches:
            try:
                val = float(cgpa_matches[0][1])
                if 1.0 <= val <= 10.0:
                    cgpa = round(val, 2)
                elif 10.0 < val <= 100.0:
                    cgpa = round(val / 10.0, 2)
            except ValueError:
                pass

        # Estimate certifications count based on keywords
        cert_keywords = ["certificat", "credential", "license"]
        certs_count = 0
        combined_text = (
            " ".join(resume.education or [])
            + " "
            + " ".join(resume.projects or [])
            + " "
            + " ".join(resume.experience or [])
        )
        for term in cert_keywords:
            certs_count += len(re.findall(rf"\b{term}", combined_text, re.IGNORECASE))

        return Response(
            {
                "cgpa": cgpa,
                "skills": skills_count,
                "projects": projects_count,
                "internship": has_internship,
                "certifications": min(8, certs_count),
                "dsa": 6,
                "communication": 6,
                "resume_id": resume.id,
                "resume_title": resume.title,
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        """Run ML prediction based on incoming metrics payload."""
        serializer = PredictionInputSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        try:
            model, metadata = ModelLoader.get_model_and_metadata()
        except FileNotFoundError as e:
            return Response({"error": str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        # Organize input vector according to training order
        features = [
            data["cgpa"],
            data["skills"],
            data["projects"],
            data["internship"],
            data["certifications"],
            data["dsa"],
            data["communication"],
        ]

        # Apply standard scaling
        features_arr = np.array([features], dtype=np.float32)
        mean = np.array(metadata["mean"], dtype=np.float32)
        std = np.array(metadata["std"], dtype=np.float32)
        features_scaled = (features_arr - mean) / std

        # Run NumPy model forward pass
        preds = model.forward(features_scaled)

        # 1. Employability head (Sigmoid)
        employability_prob = float(preds[0][0][0])

        # 2. Job Role head (Softmax)
        role_probs = preds[1][0]
        recommended_role_idx = int(np.argmax(role_probs))
        recommended_role = metadata["roles"][recommended_role_idx]

        # 3. Salary head (Linear regression)
        predicted_salary = float(preds[2][0][0])
        salary_min = max(3.0, round(predicted_salary - 1.5, 1))
        salary_max = round(predicted_salary + 1.5, 1)

        return Response(
            {
                "employability_score": round(employability_prob * 100, 2),
                "suitable_role": recommended_role,
                "salary_range_min": salary_min,
                "salary_range_max": salary_max,
                "salary_currency": "INR",
                "salary_unit": "LPA",
            },
            status=status.HTTP_200_OK,
        )
