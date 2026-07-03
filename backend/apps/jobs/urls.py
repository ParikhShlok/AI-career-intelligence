from rest_framework.routers import DefaultRouter

from apps.jobs.views import JobListingViewSet

app_name = "jobs"

router = DefaultRouter()
router.register("jobs", JobListingViewSet, basename="job")

urlpatterns = router.urls

