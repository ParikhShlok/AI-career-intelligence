# AI Career Intelligence Setup Guide

This guide covers the fastest local setup path, including the exact `.env` files you need.

---

## Step 1: Backend Setup

1. Open a terminal and go to the backend folder:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   - Windows PowerShell:
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - Windows CMD:
     ```cmd
     python -m venv .venv
     .venv\Scripts\activate.bat
     ```
   - Linux/macOS:
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```

3. Install backend dependencies:
   ```bash
   pip install -r requirements/dev.txt
   ```

---

## Step 2: Backend `.env` File

The backend reads the `.env` file from the project root, one level above `backend/`.

1. Create the file by copying the example:
   - Windows PowerShell:
     ```powershell
     Copy-Item ..\.env.example ..\.env
     ```
   - Windows CMD:
     ```cmd
     copy ..\.env.example ..\.env
     ```
   - Linux/macOS:
     ```bash
     cp ../.env.example ../.env
     ```

2. Open the new `../.env` file and keep these values for the fastest zero-setup run:
   ```env
   DJANGO_SECRET_KEY=replace-me-with-a-long-random-secret
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   DJANGO_CORS_ALLOWED_ORIGINS=http://localhost:5173

   USE_SQLITE=True

   MYSQL_DATABASE=career_intelligence
   MYSQL_USER=career_user
   MYSQL_PASSWORD=career_password
   MYSQL_ROOT_PASSWORD=root_password
   MYSQL_HOST=127.0.0.1
   MYSQL_PORT=3306

   JWT_ACCESS_TOKEN_MINUTES=30
   JWT_REFRESH_TOKEN_DAYS=7

   YOUTUBE_API_KEY=
   GITHUB_TOKEN=
   ```

3. If you want MySQL instead of SQLite, set `USE_SQLITE=False` and make sure MySQL is running on port `3306`.

---

## Step 3: Frontend `.env` File

The frontend has its own optional env file.

1. Copy the example file:
   - Windows PowerShell:
     ```powershell
     Copy-Item frontend\.env.example frontend\.env
     ```
   - Linux/macOS:
     ```bash
     cp frontend/.env.example frontend/.env
     ```

2. The default value is already correct for local development:
   ```env
   VITE_API_BASE_URL=http://localhost:8000/api/v1
   ```

---

## Step 4: Run Migrations

Apply the database schema:
```bash
python manage.py migrate
```

---

## Step 5: Train the AI Model

Generate the synthetic dataset and train the NumPy model:
```bash
python apps/prediction/services/train_model.py
```

---

## Step 6: Start the App

1. Start the backend server from `backend/`:
   ```bash
   python manage.py runserver
   ```

2. In a second terminal, start the frontend from `frontend/`:
   ```bash
   cd ../frontend
   npm install
   npm run dev
   ```

3. Open the app in your browser at `http://localhost:5173`.

---

## Step 7: Quick Verification

If you have time before submission, check the following:

- Resume upload works.
- Parsing shows skills, education, projects, and experience.
- Dashboard loads without API errors.
- Frontend can reach the backend at `http://localhost:8000/api/v1`.