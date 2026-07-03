from django.db import models


class JobListing(models.Model):
    class SourceType(models.TextChoices):
        SCRAPED = "scraped", "Scraped"
        SEED = "seed", "Seed"
        API = "api", "API"

    company = models.CharField(max_length=160)
    role = models.CharField(max_length=180)
    location = models.CharField(max_length=160, blank=True)
    skills = models.JSONField(default=list, blank=True)
    salary_min = models.PositiveIntegerField(null=True, blank=True)
    salary_max = models.PositiveIntegerField(null=True, blank=True)
    salary_currency = models.CharField(max_length=8, default="INR")
    experience_min_years = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    experience_max_years = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    description = models.TextField(blank=True)
    source = models.CharField(max_length=40, default=SourceType.SEED, choices=SourceType.choices)
    source_url = models.URLField(max_length=600, unique=True)
    posted_at = models.DateTimeField(null=True, blank=True)
    collected_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-collected_at"]
        indexes = [
            models.Index(fields=["role"]),
            models.Index(fields=["company"]),
            models.Index(fields=["source"]),
        ]

    def __str__(self):
        return f"{self.role} at {self.company}"

