from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.jobs.models import JobListing
from apps.jobs.serializers import JobListingSerializer
from apps.jobs.services.analytics import get_role_trends, get_skill_trends


class JobListingViewSet(viewsets.ReadOnlyModelViewSet):
    """Expose collected job listings and market trend summaries."""

    serializer_class = JobListingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Auto-seed if database is empty for seamless out-of-the-box developer experience
        if JobListing.objects.count() == 0:
            try:
                from apps.jobs.services.collector import seed_job_listings
                seed_job_listings()
            except Exception:
                pass

        queryset = JobListing.objects.all()
        role = self.request.query_params.get("role")
        skill = self.request.query_params.get("skill")
        if role:
            queryset = queryset.filter(role__icontains=role)
        if skill:
            queryset = queryset.filter(skills__contains=[skill.lower()])
        return queryset

    @action(detail=False, methods=["get"])
    def trends(self, request):
        return Response(
            {
                "skills": get_skill_trends(),
                "roles": get_role_trends(),
                "total_jobs": JobListing.objects.count(),
            }
        )

