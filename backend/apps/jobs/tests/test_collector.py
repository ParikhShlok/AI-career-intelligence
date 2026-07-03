from apps.jobs.services.collector import parse_generic_job_cards
from apps.jobs.services.normalization import extract_skills_from_text, parse_experience_years, parse_salary_range


def test_parse_generic_job_cards_reads_semantic_cards():
    html = """
    <article class="job-card">
      <a href="/jobs/1"><h2 class="job-title">React Django Intern</h2></a>
      <p class="company">CloudBridge</p>
      <p class="location">Bengaluru</p>
      <p>React, Django, REST API, MySQL. 0-1 years.</p>
    </article>
    """

    cards = parse_generic_job_cards(html, "https://example.com/careers")

    assert len(cards) == 1
    assert cards[0].role == "React Django Intern"
    assert cards[0].company == "CloudBridge"
    assert cards[0].source_url == "https://example.com/jobs/1"


def test_normalization_helpers_parse_job_text():
    text = "Python, Pandas and MySQL role. INR 400000-700000. 1-3 years experience."

    assert extract_skills_from_text(text) == ["mysql", "pandas", "python"]
    assert parse_salary_range(text) == (400000, 700000, "INR")
    assert parse_experience_years(text) == (1.0, 3.0)

