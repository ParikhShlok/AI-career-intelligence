# Module 6: Resume Matching and Missing-Skill Analysis

## Files Added

- `backend/apps/matching/models.py`: stores persisted resume-to-job match snapshots.
- `backend/apps/matching/services/scoring.py`: contains pure skill normalization, matching, and missing-skill ranking logic.
- `backend/apps/matching/serializers.py`: serializes match results and validates analysis requests.
- `backend/apps/matching/views.py`: exposes match history and on-demand analysis endpoints.
- `backend/apps/matching/urls.py`: registers matching API routes.
- `backend/apps/matching/tests/test_scoring.py`: verifies the core scoring behavior.

## API Endpoints

```text
GET  /api/v1/matches/
GET  /api/v1/matches/{id}/
GET  /api/v1/matches/latest/
POST /api/v1/matches/analyze/
```

All endpoints require JWT authentication.

## Analyze Request

```json
{
  "resume_id": 1,
  "job_id": 2,
  "target_role": "data analyst",
  "limit": 10
}
```

`resume_id`, `job_id`, and `target_role` are optional. If `resume_id` is omitted, the latest uploaded resume is used. If `job_id` is omitted, the resume is compared with stored jobs, optionally filtered by `target_role`.

## Important Functions and Classes

`MatchResult`

Stores a snapshot of one resume compared with one job, including match percentage, matched skills, missing skills, and extra resume skills.

`normalize_skills()`

Converts skills to a lowercase normalized set so matching is consistent across resume and job sources.

`calculate_skill_match()`

Calculates the percentage fit as matched job skills divided by total required job skills.

`build_match_result()`

Persists one calculated match snapshot.

`analyze_resume_matches()`

Coordinates selecting the resume, selecting jobs, calculating matches, sorting results, averaging scores, and ranking missing skills.

`MatchAnalysisView.post()`

Validates the request, runs analysis, and returns the match summary plus detailed job-level results.

