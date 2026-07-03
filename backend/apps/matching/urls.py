from django.urls import path
from rest_framework.routers import DefaultRouter

from apps.matching.views import MatchAnalysisView, MatchResultViewSet

app_name = "matching"

router = DefaultRouter()
router.register("matches", MatchResultViewSet, basename="match")

urlpatterns = [
    path("matches/analyze/", MatchAnalysisView.as_view(), name="match-analyze"),
    *router.urls,
]

