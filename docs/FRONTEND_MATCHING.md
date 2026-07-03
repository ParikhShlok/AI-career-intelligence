# Module 6: Frontend Matching

## Files Added

- `frontend/src/api/matchApi.js`: wraps match analysis and latest match API calls.
- `frontend/src/pages/MatchingPage.jsx`: protected match-analysis screen.

## Files Updated

- `frontend/src/routes/router.jsx`: adds the protected `/matching` route.
- `frontend/src/components/navigation/AppNavbar.jsx`: adds a matching navigation link.
- `frontend/src/pages/DashboardPage.jsx`: links the dashboard to resume matching.

## Important Functions and Components

`analyzeMatches()`

Posts optional target role and limit values to `/api/v1/matches/analyze/`.

`fetchLatestMatches()`

Loads the latest persisted match snapshots for the user's newest resume.

`SkillBadges`

Reusable component for matched, missing, and extra skill lists.

`MatchingPage.handleAnalyze()`

Runs a new match analysis and displays average score, missing-skill frequency, and job-level match details.

