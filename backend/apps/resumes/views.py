from rest_framework import parsers, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.resumes.models import Resume
from apps.resumes.serializers import ResumeSerializer, ResumeSummarySerializer


class ResumeViewSet(viewsets.ModelViewSet):
    """Upload, list, and inspect resumes owned by the authenticated user."""

    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == "list":
            return ResumeSummarySerializer
        return ResumeSerializer

    @action(detail=False, methods=["get"])
    def latest(self, request):
        resume = self.get_queryset().first()
        if not resume:
            return Response(None)
        serializer = ResumeSerializer(resume, context={"request": request})
        return Response(serializer.data)

