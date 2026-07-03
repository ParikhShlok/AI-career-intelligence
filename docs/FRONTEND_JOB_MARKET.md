# Module 5: Frontend Job Market

## Files Added

- `frontend/src/api/jobApi.js`: wraps job listing and trend API calls.
- `frontend/src/pages/JobMarketPage.jsx`: protected job market screen with filters, trends, and listing cards.

## Files Updated

- `frontend/src/routes/router.jsx`: adds the protected `/jobs` route.
- `frontend/src/components/navigation/AppNavbar.jsx`: adds a jobs navigation link.
- `frontend/src/pages/DashboardPage.jsx`: links the dashboard to job-market data.

## Important Functions and Components

`fetchJobs()`

Calls `/api/v1/jobs/` with optional role and skill filters.

`fetchJobTrends()`

Calls `/api/v1/jobs/trends/` to load skill trends, role trends, and total listing count.

`TrendList`

Reusable component for rendering skill and role ranking lists.

`formatSalary()`

Formats stored salary range values for display.

`formatExperience()`

Formats stored experience range values for display.

`JobMarketPage.loadMarketData()`

Loads filtered job listings and aggregate trend data in parallel.

