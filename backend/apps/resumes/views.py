from rest_framework import permissions, viewsets
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Resume
from .serializers import ResumeSerializer
from .services.resume_service import process_resume
from .services.parser_resume import parse_resume
from .skill_gap import analyze_skill_gap

class ResumeViewSet(viewsets.ModelViewSet):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        resume = serializer.save(user=self.request.user)
        process_resume(resume)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def latest_resume(request):
    resume = (
        Resume.objects
        .filter(user=request.user)
        .order_by("-uploaded_at")
        .first()
    )

    if not resume:
        return Response({})

    serializer = ResumeSerializer(resume)
    return Response(serializer.data)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def resume_score(request):

    resume = (
        Resume.objects
        .filter(user=request.user)
        .order_by("-uploaded_at")
        .first()
    )

    if not resume:
        return Response({"score": 0, "suggestions": []})

    result = parse_resume(resume.extracted_text)

    return Response({
        "score": result["score"],
        "suggestions": result["suggestions"],
    })

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def skill_gap_analysis(request):

    role = request.data.get("role")

    resume = (
        Resume.objects
        .filter(user=request.user)
        .order_by("-uploaded_at")
        .first()
    )

    if not resume:
        return Response({"error": "Resume not found"}, status=404)

    result = analyze_skill_gap(
        resume.skills,
        role
    )

    return Response(result)