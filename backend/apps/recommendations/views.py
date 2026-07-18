from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status

from apps.resumes.models import Resume
from apps.matching.models import MatchResult
from apps.jobs.models import JobListing
from apps.matching.services.scoring import calculate_skill_match

from apps.recommendations.services.youtube import get_youtube_recommendations
from apps.recommendations.services.github import get_github_recommendations


class RecommendationsView(APIView):
    """Suggest YouTube videos and GitHub repos for user's missing skills."""

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        # 1. Fetch latest resume
        resume = Resume.objects.filter(user=request.user).first()
        missing_skills = []

        if resume:
            # Try to get latest match results
            latest_match = MatchResult.objects.filter(user=request.user, resume=resume).order_by("-id").first()
            if latest_match and latest_match.missing_skills:
                missing_skills = latest_match.missing_skills
            else:
                # If no match results exist, run on-the-fly match against available jobs to find missing skills
                first_job = JobListing.objects.first()
                if first_job:
                    match_res = calculate_skill_match(resume.skills, first_job.skills)
                    missing_skills = match_res.get("missing_skills", [])
        
        # If no missing skills found (or no resume/jobs), fall back to hot skills
        if not missing_skills:
            missing_skills = ["Python", "React", "Django"]

        # Limit recommendations to top 3 missing skills to avoid loading too many items
        skills_to_recommend = missing_skills[:3]
        
        results = []
        for skill in skills_to_recommend:
            youtube_items = get_youtube_recommendations(skill, limit=3)
            github_items = get_github_recommendations(skill, limit=3)
            results.append({
                "skill": skill,
                "youtube": youtube_items,
                "github": github_items
            })

        return Response({
            "has_resume": resume is not None,
            "missing_skills": missing_skills,
            "recommendations": results
        }, status=status.HTTP_200_OK)
