from rest_framework import serializers
from apps.resumes.models import Resume


class PredictionInputSerializer(serializers.Serializer):
    cgpa = serializers.FloatField(min_value=0.0, max_value=10.0)
    skills = serializers.IntegerField(min_value=0)
    projects = serializers.IntegerField(min_value=0)
    internship = serializers.IntegerField(min_value=0, max_value=1)
    certifications = serializers.IntegerField(min_value=0)
    dsa = serializers.IntegerField(min_value=1, max_value=10)
    communication = serializers.IntegerField(min_value=1, max_value=10)
    resume_id = serializers.PrimaryKeyRelatedField(
        queryset=Resume.objects.all(),
        required=False,
        allow_null=True
    )

    def validate_resume_id(self, value):
        if value and value.user != self.context["request"].user:
            raise serializers.ValidationError("This resume does not belong to the authenticated user.")
        return value
