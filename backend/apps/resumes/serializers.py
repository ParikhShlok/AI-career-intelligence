from rest_framework import serializers
from .models import Resume


class ResumeSerializer(serializers.ModelSerializer):
    file = serializers.FileField(write_only=True, required=False)

    class Meta:
        model = Resume
        fields = (
            "id",
            "user",
            "title",
            "resume_file",
            "file",
            "extracted_text",
            "skills",
            "education",
            "projects",
            "experience",
            "certifications",
            "summary",
            "achievements",
            "uploaded_at",
            "score",
            "suggestions",
        )
        read_only_fields = (
            "id",
            "user",
            "uploaded_at",
            "extracted_text",
            "skills",
            "education",
            "projects",
            "experience",
            "certifications",
            "summary",
            "achievements",
            "score",
            "suggestions",
        )

    def to_internal_value(self, data):
        if "file" in data and "resume_file" not in data:
            data = data.copy()
            data["resume_file"] = data["file"]
        return super().to_internal_value(data)

    def validate(self, attrs):
        file_obj = attrs.get("file")
        resume_file = attrs.get("resume_file")

        if file_obj is None and resume_file is None:
            raise serializers.ValidationError({"file": "No file was submitted."})

        if file_obj is not None and resume_file is None:
            attrs["resume_file"] = file_obj

        return attrs

    def create(self, validated_data):
        validated_data.pop("file", None)
        return super().create(validated_data)