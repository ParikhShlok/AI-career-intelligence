from django.conf import settings
from django.db import models


class MatchResult(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="match_results")
    resume = models.ForeignKey("resumes.Resume", on_delete=models.CASCADE, related_name="match_results")
    job = models.ForeignKey("jobs.JobListing", on_delete=models.CASCADE, related_name="match_results")
    match_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    matched_skills = models.JSONField(default=list, blank=True)
    missing_skills = models.JSONField(default=list, blank=True)
    extra_resume_skills = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-match_percentage", "-created_at"]
        indexes = [
            models.Index(fields=["user", "resume"]),
            models.Index(fields=["job"]),
        ]

    def __str__(self):
        return f"{self.resume_id} -> {self.job_id}: {self.match_percentage}%"

