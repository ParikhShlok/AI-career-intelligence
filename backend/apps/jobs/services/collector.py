from dataclasses import dataclass
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from apps.jobs.models import JobListing
from apps.jobs.services.normalization import (
    extract_skills_from_text,
    parse_experience_years,
    parse_salary_range,
)


DEFAULT_HEADERS = {
    "User-Agent": "AI Career Intelligence Platform/1.0 (+educational project)",
}


SEED_JOBS = [
    {
        "company": "DataNova Labs",
        "role": "Junior Data Analyst",
        "location": "Remote",
        "skills": ["python", "pandas", "mysql", "data analysis"],
        "salary_min": 400000,
        "salary_max": 700000,
        "experience_min_years": 0,
        "experience_max_years": 2,
        "description": "Analyze datasets using Python, Pandas, MySQL, and dashboards.",
        "source_url": "https://seed.local/jobs/junior-data-analyst",
    },
    {
        "company": "CloudBridge Systems",
        "role": "Full Stack Developer Intern",
        "location": "Bengaluru",
        "skills": ["react", "django", "rest api", "mysql", "git"],
        "salary_min": 250000,
        "salary_max": 450000,
        "experience_min_years": 0,
        "experience_max_years": 1,
        "description": "Build React interfaces and Django REST APIs with MySQL.",
        "source_url": "https://seed.local/jobs/full-stack-developer-intern",
    },
    {
        "company": "VisionAI Works",
        "role": "Machine Learning Engineer Trainee",
        "location": "Hyderabad",
        "skills": ["python", "tensorflow", "keras", "numpy", "machine learning"],
        "salary_min": 500000,
        "salary_max": 900000,
        "experience_min_years": 0,
        "experience_max_years": 2,
        "description": "Train machine learning models with Python, TensorFlow, Keras, and NumPy.",
        "source_url": "https://seed.local/jobs/ml-engineer-trainee",
    },
]


@dataclass
class JobCard:
    company: str
    role: str
    location: str
    description: str
    source_url: str


def upsert_job_listing(payload, source=JobListing.SourceType.SEED):
    """Create or update a listing using source URL as the stable identity."""
    defaults = {
        "company": payload["company"],
        "role": payload["role"],
        "location": payload.get("location", ""),
        "skills": payload.get("skills", []),
        "salary_min": payload.get("salary_min"),
        "salary_max": payload.get("salary_max"),
        "salary_currency": payload.get("salary_currency", "INR"),
        "experience_min_years": payload.get("experience_min_years"),
        "experience_max_years": payload.get("experience_max_years"),
        "description": payload.get("description", ""),
        "source": source,
    }
    listing, created = JobListing.objects.update_or_create(
        source_url=payload["source_url"],
        defaults=defaults,
    )
    return listing, created


def seed_job_listings():
    """Load deterministic starter job listings for local development."""
    created_count = 0
    updated_count = 0
    for payload in SEED_JOBS:
        _, created = upsert_job_listing(payload, source=JobListing.SourceType.SEED)
        if created:
            created_count += 1
        else:
            updated_count += 1
    return {"created": created_count, "updated": updated_count}


def parse_generic_job_cards(html, base_url):
    """Extract job cards from common semantic HTML structures."""
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.select("[data-job-card], .job-card, article, .job")
    parsed_cards = []

    for card in cards:
        role_node = card.select_one("[data-role], .role, .job-title, h1, h2, h3")
        company_node = card.select_one("[data-company], .company, .employer")
        location_node = card.select_one("[data-location], .location")
        link_node = card.select_one("a[href]")
        description = card.get_text(" ", strip=True)

        if not role_node or not company_node:
            continue

        source_url = urljoin(base_url, link_node["href"]) if link_node else f"{base_url}#job-{len(parsed_cards) + 1}"
        parsed_cards.append(
            JobCard(
                company=company_node.get_text(" ", strip=True),
                role=role_node.get_text(" ", strip=True),
                location=location_node.get_text(" ", strip=True) if location_node else "",
                description=description,
                source_url=source_url,
            )
        )

    return parsed_cards


def collect_from_url(url, timeout=15):
    """Fetch one HTML job source and persist detected job cards."""
    response = requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout)
    response.raise_for_status()
    cards = parse_generic_job_cards(response.text, url)

    created_count = 0
    updated_count = 0
    for card in cards:
        salary_min, salary_max, currency = parse_salary_range(card.description)
        experience_min, experience_max = parse_experience_years(card.description)
        payload = {
            "company": card.company,
            "role": card.role,
            "location": card.location,
            "description": card.description,
            "source_url": card.source_url,
            "skills": extract_skills_from_text(card.description),
            "salary_min": salary_min,
            "salary_max": salary_max,
            "salary_currency": currency,
            "experience_min_years": experience_min,
            "experience_max_years": experience_max,
        }
        _, created = upsert_job_listing(payload, source=JobListing.SourceType.SCRAPED)
        if created:
            created_count += 1
        else:
            updated_count += 1

    return {"created": created_count, "updated": updated_count, "seen": len(cards)}

