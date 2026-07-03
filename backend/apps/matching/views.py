from django.shortcuts import get_object_or_404
from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.matching.models import MatchResult
from apps.matching.serializers import (
    MatchAnalysisRequestSerializer,
    MatchResultSerializer,
)
from apps.matching.services.scoring import analyze_resume_matches
from apps.resumes.models import Resume


class MatchResultViewSet(viewsets.ReadOnlyModelViewSet):
    """List previous match snapshots for the authenticated user."""

    serializer_class = MatchResultSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = MatchResult.objects.filter(user=self.request.user).select_related("resume", "job")
        resume_id = self.request.query_params.get("resume_id")
        if resume_id:
            queryset = queryset.filter(resume_id=resume_id)
        return queryset

    @action(detail=False, methods=["get"])
    def latest(self, request):
        resume = Resume.objects.filter(user=request.user).first()
        if not resume:
            return Response({"resume": None, "matches": []})
        matches = self.get_queryset().filter(resume=resume)[:10]
        return Response(
            {
                "resume": {"id": resume.id, "title": resume.title},
                "matches": MatchResultSerializer(matches, many=True).data,
            }
        )


class MatchAnalysisView(APIView):
    """Run resume-to-job matching and persist the calculated snapshots."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = MatchAnalysisRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        resume_id = data.get("resume_id")
        if resume_id:
            get_object_or_404(Resume, id=resume_id, user=request.user)

        analysis = analyze_resume_matches(
            user=request.user,
            resume_id=resume_id,
            job_id=data.get("job_id"),
            target_role=data.get("target_role", ""),
            limit=data.get("limit", 10),
        )
        resume = analysis["resume"]

        return Response(
            {
                "resume_id": resume.id if resume else None,
                "resume_title": resume.title if resume else None,
                "average_match_percentage": analysis["average_match_percentage"],
                "missing_skills": analysis["missing_skills"],
                "matches": MatchResultSerializer(analysis["matches"], many=True).data,
            }
        )

