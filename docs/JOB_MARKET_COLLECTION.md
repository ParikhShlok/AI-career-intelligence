# Module 5: Job Market Collection and Scraping

## Files Added

- `backend/apps/jobs/models.py`: stores job listings, skills, salary, experience, and source metadata.
- `backend/apps/jobs/services/collector.py`: loads seed listings and scrapes HTML job cards with BeautifulSoup.
- `backend/apps/jobs/services/normalization.py`: extracts skills, salary ranges, and experience ranges from job text.
- `backend/apps/jobs/services/analytics.py`: aggregates skill and role trends.
- `backend/apps/jobs/serializers.py`: serializes job listing data.
- `backend/apps/jobs/views.py`: exposes read-only job listing and trend APIs.
- `backend/apps/jobs/management/commands/collect_jobs.py`: command for seed loading and live HTML collection.
- `backend/apps/jobs/tests/test_collector.py`: verifies collector and parser helpers.

## API Endpoints

```text
GET /api/v1/jobs/
GET /api/v1/jobs/{id}/
GET /api/v1/jobs/trends/
```

Query filters:

```text
GET /api/v1/jobs/?role=data
GET /api/v1/jobs/?skill=python
```

All endpoints require JWT authentication.

## Management Commands

Load deterministic development data:

```bash
python manage.py collect_jobs --seed
```

Scrape a static HTML source with common job-card markup:

```bash
python manage.py collect_jobs --url https://example.com/careers
```

You can combine both:

```bash
python manage.py collect_jobs --seed --url https://example.com/careers
```

## Important Functions and Classes

`JobListing`

Stores company, role, location, skills, salary range, experience range, description, source URL, and collection metadata.

`seed_job_listings()`

Creates or updates starter job listings so local dashboards work without live scraping.

`collect_from_url()`

Fetches a source URL with polite headers, parses job cards, extracts skills/salary/experience, and persists listings.

`parse_generic_job_cards()`

Uses BeautifulSoup to parse common job-card HTML structures such as `.job-card`, `article`, and `[data-job-card]`.

`upsert_job_listing()`

Deduplicates by `source_url` using `update_or_create`.

`extract_skills_from_text()`

Detects known skills from job descriptions using the same starter taxonomy as resume parsing.

`parse_salary_range()`

Reads simple INR salary ranges from text.

`parse_experience_years()`

Reads common experience phrases such as `1-3 years`.

`get_skill_trends()`

Aggregates the most requested skills across stored job listings.

`get_role_trends()`

Aggregates the most common job role titles.

