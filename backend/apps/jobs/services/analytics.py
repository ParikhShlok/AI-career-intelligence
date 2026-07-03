from collections import Counter

from apps.jobs.models import JobListing


def get_skill_trends(limit=12):
    """Return the most common skills across stored job listings."""
    counter = Counter()
    for skills in JobListing.objects.values_list("skills", flat=True):
        counter.update(skills or [])
    return [{"skill": skill, "count": count} for skill, count in counter.most_common(limit)]


def get_role_trends(limit=10):
    """Return the most common role titles in stored job listings."""
    counter = Counter(JobListing.objects.values_list("role", flat=True))
    return [{"role": role, "count": count} for role, count in counter.most_common(limit)]

