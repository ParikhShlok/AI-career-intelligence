from rest_framework import serializers

from apps.matching.models import MatchResult


class MatchResultSerializer(serializers.ModelSerializer):
    job_role = serializers.CharField(source="job.role", read_only=True)
    company = serializers.CharField(source="job.company", read_only=True)
    location = serializers.CharField(source="job.location", read_only=True)
    job_skills = serializers.JSONField(source="job.skills", read_only=True)
    salary_min = serializers.IntegerField(source="job.salary_min", read_only=True)
    salary_max = serializers.IntegerField(source="job.salary_max", read_only=True)
    salary_currency = serializers.CharField(source="job.salary_currency", read_only=True)

    class Meta:
        model = MatchResult
        fields = (
            "id",
            "resume",
            "job",
            "job_role",
            "company",
            "location",
            "job_skills",
            "salary_min",
            "salary_max",
            "salary_currency",
            "match_percentage",
            "matched_skills",
            "missing_skills",
            "extra_resume_skills",
            "created_at",
        )
        read_only_fields = fields


class MatchAnalysisRequestSerializer(serializers.Serializer):
    resume_id = serializers.IntegerField(required=False)
    job_id = serializers.IntegerField(required=False)
    target_role = serializers.CharField(required=False, allow_blank=True)
    limit = serializers.IntegerField(required=False, min_value=1, max_value=50, default=10)


class MatchAnalysisResponseSerializer(serializers.Serializer):
    resume_id = serializers.IntegerField(allow_null=True)
    resume_title = serializers.CharField(allow_null=True)
    average_match_percentage = serializers.DecimalField(max_digits=5, decimal_places=2)
    missing_skills = serializers.ListField()
    matches = MatchResultSerializer(many=True)

