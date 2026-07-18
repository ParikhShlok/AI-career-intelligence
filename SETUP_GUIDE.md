# AI Career Intelligence Setup Guide

This guide will help you set up and run the AI Career Intelligence Platform locally. It includes instructions for both MySQL and a zero-config SQLite setup.

---

## 🛠️ Step 1: Initial Backend Setup

1. **Open your terminal** and navigate to the `backend` directory:
   ```bash
   cd backend
   ```

2. **Activate the Virtual Environment**:
   - **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **Linux/macOS:**
     ```bash
     source .venv/bin/activate
     ```

---

## ⚙️ Step 2: Environment Configuration

We support a **zero-dependency SQLite database** option so you do not need to install MySQL or Docker to test the application immediately.

1. Create a `.env` file in the project root directory (one level up from `backend/`) by copying the example file:
   - **Windows (PowerShell):**
     ```powershell
     copy ..\.env.example ..\.env
     ```
   - **Linux/macOS:**
     ```bash
     cp ../.env.example ../.env
     ```

2. Open the newly created `../.env` file and set the `USE_SQLITE` variable to `True` for zero-config startup:
   ```env
   USE_SQLITE=True
   ```
   *(If you prefer to use MySQL, make sure MySQL is running on port 3306 or start the docker container using `docker compose up -d mysql` before proceeding).*

---

## 💾 Step 3: Run Database Migrations

Apply database schemas inside your active virtual environment:
```bash
python manage.py migrate
```

---

## 🧠 Step 4: Train the AI NumPy Model

Train the custom multi-output neural network and generate the synthetic career intelligence dataset:
```bash
python apps/prediction/services/train_model.py
```
This script will output validation metrics for the three prediction tasks (employability probability, career role, and projected salary) and save the trained weights to the resources folder.

---

## 💼 Step 4.5: Populate Job Listings (Optional, Auto-seeded)

The platform will **automatically seed starter job listings** (DataNova, CloudBridge, VisionAI) in the database the first time you load the Jobs or Match pages.

If you want to manually seed or scrape live HTML job listings, run the following commands inside the `backend/` directory with your virtual environment active:
- **Seed starter listings manually:**
  ```bash
  python manage.py collect_jobs --seed
  ```
- **Scrape live job listings from a custom HTML URL:**
  ```bash
  python manage.py collect_jobs --url "https://example-jobs.com/list"
  ```

---

## 🚀 Step 5: Start Backend & Frontend Servers

### 1. Launch the Backend REST API
In the `backend` directory terminal:
```bash
python manage.py runserver
```
The Django server will start at `http://127.0.0.1:8000/`.

### 2. Launch the React Frontend
Open a new terminal window, navigate to the `frontend` folder, install npm modules, and start Vite:
```bash
cd frontend
npm install
npm run dev
```
Open your browser at the Vite URL (typically `http://localhost:5173`).

---

## 🧪 Step 6: Running Tests

To run the full suite of automated tests and verify the code:
```bash
# Inside backend/ directory with active .venv:
pytest
```
