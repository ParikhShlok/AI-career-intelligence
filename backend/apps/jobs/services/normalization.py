import re

from apps.resumes.services.parser import SKILL_KEYWORDS


def normalize_skill(skill):
    """Normalize skill names for matching and aggregation."""
    return re.sub(r"\s+", " ", skill.strip().lower())


def extract_skills_from_text(text):
    """Detect known skills from a job description or job card text."""
    lowered = text.lower()
    skills = []
    for skill in SKILL_KEYWORDS:
        pattern = rf"(?<![a-z0-9+#.-]){re.escape(skill)}(?![a-z0-9+#.-])"
        if re.search(pattern, lowered):
            skills.append(normalize_skill(skill))
    return sorted(set(skills))


def parse_experience_years(text):
    """Parse common experience ranges such as '2-4 years' from text."""
    match = re.search(r"(\d+(?:\.\d+)?)\s*(?:-|to)\s*(\d+(?:\.\d+)?)\s*(?:years|yrs)", text, re.IGNORECASE)
    if match:
        return float(match.group(1)), float(match.group(2))

    match = re.search(r"(\d+(?:\.\d+)?)\+?\s*(?:years|yrs)", text, re.IGNORECASE)
    if match:
        value = float(match.group(1))
        return value, None

    return None, None


def parse_salary_range(text):
    """Parse simple salary ranges from scraped text."""
    normalized = text.replace(",", "")
    match = re.search(r"(?:₹|rs\.?|inr)?\s*(\d{5,8})\s*(?:-|to)\s*(?:₹|rs\.?|inr)?\s*(\d{5,8})", normalized, re.IGNORECASE)
    if match:
        return int(match.group(1)), int(match.group(2)), "INR"
    return None, None, "INR"
