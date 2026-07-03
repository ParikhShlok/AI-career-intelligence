from rest_framework import serializers

from apps.jobs.models import JobListing


class JobListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobListing
        fields = (
            "id",
            "company",
            "role",
            "location",
            "skills",
            "salary_min",
            "salary_max",
            "salary_currency",
            "experience_min_years",
            "experience_max_years",
            "description",
            "source",
            "source_url",
            "posted_at",
            "collected_at",
            "updated_at",
        )
        read_only_fields = fields

