from pathlib import Path

from rest_framework import serializers

from apps.resumes.models import Resume
from apps.resumes.services.parser import parse_resume_pdf


class ResumeSerializer(serializers.ModelSerializer):
    file = serializers.FileField(write_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Resume
        fields = (
            "id",
            "title",
            "file",
            "file_url",
            "original_filename",
            "extracted_text",
            "skills",
            "education",
            "projects",
            "experience",
            "processing_status",
            "processing_error",
            "uploaded_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "file_url",
            "original_filename",
            "extracted_text",
            "skills",
            "education",
            "projects",
            "experience",
            "processing_status",
            "processing_error",
            "uploaded_at",
            "updated_at",
        )

    def get_file_url(self, obj):
        request = self.context.get("request")
        if not obj.file:
            return None
        if request:
            return request.build_absolute_uri(obj.file.url)
        return obj.file.url

    def validate_file(self, uploaded_file):
        extension = Path(uploaded_file.name).suffix.lower()
        if extension != ".pdf":
            raise serializers.ValidationError("Only PDF resumes are supported.")
        if uploaded_file.size > 5 * 1024 * 1024:
            raise serializers.ValidationError("Resume file size must be 5 MB or smaller.")
        return uploaded_file

    def create(self, validated_data):
        request = self.context["request"]
        uploaded_file = validated_data["file"]
        resume = Resume.objects.create(
            user=request.user,
            title=validated_data["title"],
            file=uploaded_file,
            original_filename=uploaded_file.name,
        )
        self._parse_resume(resume)
        return resume

    def _parse_resume(self, resume):
        try:
            resume.file.open("rb")
            parsed_resume = parse_resume_pdf(resume.file)
            resume.extracted_text = parsed_resume.extracted_text
            resume.skills = parsed_resume.skills
            resume.education = parsed_resume.education
            resume.projects = parsed_resume.projects
            resume.experience = parsed_resume.experience
            resume.processing_status = Resume.ProcessingStatus.PROCESSED
            resume.processing_error = ""
        except Exception as exc:
            resume.processing_status = Resume.ProcessingStatus.FAILED
            resume.processing_error = str(exc)
        finally:
            try:
                resume.file.close()
            except Exception:
                pass
        resume.save(
            update_fields=[
                "extracted_text",
                "skills",
                "education",
                "projects",
                "experience",
                "processing_status",
                "processing_error",
                "updated_at",
            ]
        )


class ResumeSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ("id", "title", "skills", "processing_status", "uploaded_at")

