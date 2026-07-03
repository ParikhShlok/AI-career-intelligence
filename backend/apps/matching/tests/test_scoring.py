from decimal import Decimal

from apps.matching.services.scoring import calculate_skill_match


def test_calculate_skill_match_returns_score_and_missing_skills():
    result = calculate_skill_match(
        resume_skills=["Python", "React", "Git"],
        job_skills=["python", "django", "react", "mysql"],
    )

    assert result["match_percentage"] == Decimal("50.00")
    assert result["matched_skills"] == ["python", "react"]
    assert result["missing_skills"] == ["django", "mysql"]
    assert result["extra_resume_skills"] == ["git"]


def test_calculate_skill_match_handles_empty_job_skills():
    result = calculate_skill_match(resume_skills=["Python"], job_skills=[])

    assert result["match_percentage"] == Decimal("0.00")
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []
    assert result["extra_resume_skills"] == ["python"]

