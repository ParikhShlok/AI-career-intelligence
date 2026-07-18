from collections import Counter
from decimal import Decimal, ROUND_HALF_UP

from apps.jobs.models import JobListing
from apps.jobs.services.normalization import normalize_skill
from apps.matching.models import MatchResult
from apps.resumes.models import Resume


def normalize_skills(skills):
    """Convert a skill list into a normalized set."""
    return {normalize_skill(skill) for skill in skills or [] if skill}


def calculate_skill_match(resume_skills, job_skills):
    """Calculate matched, missing, extra skills and percentage fit."""
    resume_set = normalize_skills(resume_skills)
    job_set = normalize_skills(job_skills)

    if not job_set:
        return {
            "match_percentage": Decimal("0.00"),
            "matched_skills": [],
            "missing_skills": [],
            "extra_resume_skills": sorted(resume_set),
        }

    matched_skills = sorted(resume_set & job_set)
    missing_skills = sorted(job_set - resume_set)
    extra_resume_skills = sorted(resume_set - job_set)
    score = (Decimal(len(matched_skills)) / Decimal(len(job_set)) * Decimal("100")).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )

    return {
        "match_percentage": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_resume_skills": extra_resume_skills,
    }


def build_match_result(user, resume, job):
    """Create a persisted match snapshot for one resume and one job."""
    result = calculate_skill_match(resume.skills, job.skills)
    return MatchResult.objects.create(
        user=user,
        resume=resume,
        job=job,
        match_percentage=result["match_percentage"],
        matched_skills=result["matched_skills"],
        missing_skills=result["missing_skills"],
        extra_resume_skills=result["extra_resume_skills"],
    )


def get_resume_for_analysis(user, resume_id=None):
    """Return an owned resume by id, or the user's latest resume."""
    queryset = Resume.objects.filter(user=user)
    if resume_id:
        return queryset.get(id=resume_id)
    return queryset.first()


def get_jobs_for_analysis(job_id=None, target_role=""):
    """Return jobs scoped by explicit id or optional target role."""
    if JobListing.objects.count() == 0:
        try:
            from apps.jobs.services.collector import seed_job_listings
            seed_job_listings()
        except Exception:
            pass
    queryset = JobListing.objects.all()
    if job_id:
        return queryset.filter(id=job_id)
    if target_role:
        queryset = queryset.filter(role__icontains=target_role)
    return queryset


def summarize_missing_skills(match_results):
    """Rank missing skills by frequency across match results."""
    counter = Counter()
    for result in match_results:
        counter.update(result.missing_skills or [])
    return [{"skill": skill, "count": count} for skill, count in counter.most_common()]


def analyze_resume_matches(user, resume_id=None, job_id=None, target_role="", limit=10):
    """Compare a resume with stored job listings and persist the snapshots."""
    resume = get_resume_for_analysis(user, resume_id)
    if not resume:
        return {
            "resume": None,
            "matches": [],
            "average_match_percentage": Decimal("0.00"),
            "missing_skills": [],
        }

    jobs = get_jobs_for_analysis(job_id=job_id, target_role=target_role)[:limit]
    results = [build_match_result(user, resume, job) for job in jobs]
    ordered_results = sorted(results, key=lambda item: item.match_percentage, reverse=True)

    if ordered_results:
        average = sum((result.match_percentage for result in ordered_results), Decimal("0.00")) / Decimal(
            len(ordered_results)
        )
        average = average.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    else:
        average = Decimal("0.00")

    return {
        "resume": resume,
        "matches": ordered_results,
        "average_match_percentage": average,
        "missing_skills": summarize_missing_skills(ordered_results),
    }

