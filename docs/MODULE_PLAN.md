# Step-by-Step Module Plan

## Module 1: Foundation Scaffold

Create the repository shape, environment configuration, settings split, dependency files, and documentation.

## Module 2: Authentication

Backend:
- Custom user model
- Register API
- Login API
- JWT refresh API
- Authenticated profile API

Frontend:
- Login page
- Register page
- Auth state management
- Protected routes

## Module 3: Resume Upload and Parsing

Backend:
- Resume model
- PDF upload API
- PDF text extraction service
- Skill, education, project, and experience extraction services

Frontend:
- Resume upload component
- Parsed resume preview
- Upload history

## Module 4: Job Market Collection

Backend:
- Job listing model
- Scraper service with BeautifulSoup
- Optional Selenium adapter only for dynamic pages
- Periodic update command

Frontend:
- Job trends view
- Skills demand view

## Module 5: Resume Matching

Backend:
- Skill normalization
- Match score calculation
- Missing skill detection

Frontend:
- Match percentage display
- Missing skills list
- Target role comparison

## Module 6: AI Prediction

Backend:
- ML dataset pipeline
- Keras model training script
- Prediction API
- Salary range recommendation

Frontend:
- Employability score
- Suitable roles
- Salary range view

## Module 7: Learning Recommendations

Backend:
- YouTube API client
- GitHub API client
- Resource ranking service

Frontend:
- Recommended videos
- Recommended repositories
- Skill-based learning paths

## Module 8: Dashboard

Frontend:
- Resume score cards
- Employability analytics
- Skill trends
- Job trends
- Missing skill charts

## Module 9: Production Hardening

- Tests
- Logging
- Security settings
- Docker build files
- CI-ready commands
- Deployment guide

