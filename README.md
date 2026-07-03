# AI Career Intelligence Platform

A production-ready, full-stack career platform designed to help students analyze resumes, parse skills/experience, match themselves with current job listings, predict employability, recommend suitable roles, and project salary ranges using deep learning.

---

## 🚀 What We Do In This Project

This platform is divided into modular backend apps and reusable frontend components.

1. **User Authentication:** Robust account creation, login, profile setup, and secure JWT-based authorization (Access + Refresh tokens).
2. **Resume PDF Parsing:** Automated PDF text extraction that analyzes and sections content into **Detected Skills**, **Education**, **Projects**, and **Experience**.
3. **Job Market Scraper:** Beautiful Soup scraping scripts that pull jobs periodically, capturing roles, companies, required skills, and salary metrics.
4. **Resume Matching:** Smart token matching that compares parsed resume skills with scraped job listings to compute a Match Percentage and identify **Missing Skills**.
5. **AI Prediction (Module 7):** A custom **Multi-Output Feedforward Neural Network** that outputs:
   - **Employability Confidence:** Likelihood of clearing initial resume screenings (Sigmoid output).
   - **Suitable Career Role:** Recommended path among Frontend, Backend, Full Stack, DevOps, Data Analyst, or ML Engineer (Softmax output).
   - **Estimated Salary Range:** LPA projections matching the student's metrics (Linear Regression).
6. **Dashboard Analytics:** High-level dashboard summary showing resume score, employability metrics, recommended roles, and interactive routes.

---

## 🛠️ Architecture & ML Pipeline

### Python 3.14 Compatibility & NumPy Neural Network
Because standard TensorFlow/Keras does not yet distribute pre-compiled packages for **Python 3.14**, we engineered a **pure NumPy Multi-Output Neural Network (`NPMultiOutputNN`)** from scratch:
- **Input Dimensions:** 7 features (`cgpa`, `skills_count`, `projects_count`, `internship_flag`, `certifications_count`, `dsa_score`, `communication_score`).
- **Layers:** 2 hidden layers (64 & 32 units) utilizing **ReLU** activation and **He Initialization**.
- **Outputs (Three Heads):**
  1. *Employability* (Sigmoid activation + Binary Cross Entropy loss).
  2. *Suitable Role* (Softmax activation + Sparse Categorical Cross Entropy loss).
  3. *Salary Projections* (Linear activation + Mean Squared Error loss).
- **Optimization:** An implementation of the **Adam Optimizer** built in pure NumPy to ensure rapid convergence and lightweight, zero-dependency model inference.

---

## 💻 Local Setup & Installation

### 1. Prerequisites
- **Python:** Version 3.10+ (Fully compatible with Python 3.14.2)
- **Node.js:** LTS version
- **Docker:** (Optional, for launching local MySQL database)

---

### 2. Database Setup
Launch MySQL container using Docker Compose:
```bash
docker compose up -d mysql
```
*Note: If running MySQL locally without Docker, ensure you create a database named `career_intelligence` matching the parameters in `.env`.*

---

### 3. Backend Setup & Model Training
Navigate to the backend directory, initialize a virtual environment, install requirements, run migrations, and **train the AI model**:

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Windows (CMD):
.venv\Scripts\activate.bat
# Linux/macOS:
source .venv/bin/activate

# Install dependencies (automatically excludes tensorflow due to Python 3.14 compat)
pip install -r requirements/dev.txt

# Copy environment variables configuration
copy ..\.env.example ..\.env

# Run database migrations
python manage.py migrate

# Generate synthetic training dataset & Train the AI model
python apps/prediction/services/train_model.py

# Launch development server
python manage.py runserver
```

---

### 4. Frontend Setup
Navigate to the frontend directory, install npm packages, and start Vite's local dev server:

```bash
# Navigate to frontend
cd ../frontend

# Install dependencies
npm install

# Start Vite dev server
npm run dev
```
Open your browser at `http://localhost:5173`.

---

## 🎯 How to Present & Demo This Project

Follow this narrative script when presenting this application to recruiters, professors, or peers:

### 1. The Welcome & Authentication Flow
- Show the clean **Home Page** with the landing details and call to action.
- Navigate to **Register / Login** and sign in. Note the JWT authentication securing routes.

### 2. Resume Upload & PDF Parsing
- Go to the **Upload Resume** page.
- Select a student PDF resume and hit upload. Show the parsing spinner.
- Point out the extracted data: **Detected Skills**, **Projects count**, and **Internship flags** parsed instantly from the document.

### 3. Job Market Demands
- Click **View Jobs** to show the scraped job listings.
- Explain that the platform parses job market expectations in real-time to locate salary trends and highly requested technologies.

### 4. Skill Match Analysis
- Select your uploaded resume and click **Match Resume**.
- Showcase the results page:
  - Match percentage indicator.
  - Clear breakdown of **Matched Skills** and **Missing Skills** (which guides the user on what to learn next).

### 5. Running AI Predictions (Highlight of the Demo!)
- Navigate to the **AI Predictor** page (or click *Run Prediction* from the Dashboard).
- Point out how the form **automatically pre-populates** fields from the uploaded resume (like number of skills and projects, and internship history).
- Explain that CGPA, DSA score, and Communication rating are adjusted via sliders:
  - Slide *CGPA* from 6.0 to 9.2.
  - Slide *DSA & Problem Solving* up to 9.
- Click **Run AI Prediction** to compute predictions in real-time.
- Present the 3 outputs calculated by the custom NumPy neural network:
  - **Employability Confidence:** (e.g., 88.5% confidence score).
  - **Suitable Career Path:** (e.g., Full Stack Developer recommended).
  - **Estimated Salary Range:** (e.g., 7.5 - 10.5 LPA).
- Toggle parameters (e.g. increase skills or certifications) and re-run prediction to show how predictions dynamically shift with student growth.

### 6. The Dashboard Summary
- Show the **Dashboard Page** summarizing the current status, prompting the student's next learning moves.
