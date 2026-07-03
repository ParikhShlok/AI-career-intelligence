# Module 4: Frontend Resume Upload

## Files Added

- `frontend/src/api/resumeApi.js`: wraps resume API calls.
- `frontend/src/pages/ResumeUploadPage.jsx`: authenticated PDF upload and parsed resume preview screen.

## Files Updated

- `frontend/src/api/client.js`: lets Axios choose the correct content type for JSON and multipart requests.
- `frontend/src/routes/router.jsx`: adds the protected `/resumes` route.
- `frontend/src/pages/DashboardPage.jsx`: links users to resume upload.
- `frontend/src/components/navigation/AppNavbar.jsx`: adds a resume navigation link.

## Important Functions and Components

`uploadResume()`

Builds a `FormData` payload with `title` and `file`, then posts it to `/api/v1/resumes/`.

`fetchLatestResume()`

Loads the authenticated user's latest parsed resume.

`SectionList`

Reusable display component for parsed skills, education, projects, and experience.

`ResumeUploadPage.handleSubmit()`

Submits the selected PDF resume, stores the parsed response, clears the form, and renders the extracted result.

`ResumeUploadPage.formatApiError()`

Normalizes backend validation errors into readable form messages.

