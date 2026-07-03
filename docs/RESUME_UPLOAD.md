# Module 4: Resume Upload and PDF Parsing

## Files Added

- `backend/apps/resumes/models.py`: stores uploaded resume files and extracted resume data.
- `backend/apps/resumes/services/parser.py`: extracts PDF text, skills, education, projects, and experience.
- `backend/apps/resumes/serializers.py`: validates PDF uploads and serializes parsed resume data.
- `backend/apps/resumes/views.py`: exposes protected resume upload/list/detail APIs.
- `backend/apps/resumes/urls.py`: registers resume API routes with a DRF router.
- `backend/apps/resumes/tests/test_parser.py`: verifies deterministic parser helpers.

## API Endpoints

```text
GET    /api/v1/resumes/
POST   /api/v1/resumes/
GET    /api/v1/resumes/{id}/
PUT    /api/v1/resumes/{id}/
PATCH  /api/v1/resumes/{id}/
DELETE /api/v1/resumes/{id}/
GET    /api/v1/resumes/latest/
```

All endpoints require JWT authentication.

## Important Functions and Classes

`Resume`

Stores the uploaded PDF file, owner, original filename, extracted text, detected skills, parsed sections, processing status, and parsing errors.

`extract_text_from_pdf()`

Uses `pypdf.PdfReader` to read text from each page of a PDF.

`extract_skills()`

Compares normalized resume text against a starter skill taxonomy and returns sorted detected skills.

`extract_section_lines()`

Finds likely section content for education, projects, and experience based on common resume headings.

`parse_resume_pdf()`

Coordinates PDF extraction and structured field detection, returning a `ParsedResume` object.

`ResumeSerializer.validate_file()`

Rejects non-PDF files and files larger than 5 MB.

`ResumeSerializer.create()`

Creates the resume record for the authenticated user and immediately parses the uploaded PDF.

`ResumeViewSet.get_queryset()`

Restricts resume access to the authenticated user's own resumes.

`ResumeViewSet.latest()`

Returns the user's most recently uploaded resume, or `null` if none exists.

