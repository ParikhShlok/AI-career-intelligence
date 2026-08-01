from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    ResumeViewSet,
    latest_resume,
    resume_score,
    skill_gap_analysis,
)

router = DefaultRouter()
router.register("", ResumeViewSet, basename="resume")

urlpatterns = [

    # Custom URLs FIRST
    path("latest/", latest_resume),
    path("score/", resume_score),
    path("skill-gap/", skill_gap_analysis),

    # Router LAST
    path("", include(router.urls)),
]