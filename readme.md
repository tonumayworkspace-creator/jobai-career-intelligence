# JobAI — AI Career Intelligence Platform

<p align="center">
  <img src="screenshots/ui-main.png" alt="JobAI UI" width="800" />
</p>

<p align="center">
  <b>An end-to-end AI-powered system that predicts best-fit companies and recommends opportunities using machine learning, served via a Flask API and showcased through a premium, futuristic UI.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue" />
  <img src="https://img.shields.io/badge/Flask-API-green" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange" />
  <img src="https://img.shields.io/badge/Status-Production--Ready-brightgreen" />
  <img src="https://img.shields.io/badge/Frontend-HTML%2FCSS%2FJS-purple" />
  <img src="https://img.shields.io/badge/License-MIT-lightgrey" />
</p>

---

## 🚀 Overview

**JobAI** is a full-stack AI project that simulates a real-world career intelligence system. It takes structured candidate preferences (role, city, package, etc.) and:

- Predicts the most suitable company using a trained ML model
- Recommends multiple companies based on similarity logic
- Serves predictions via a production-style Flask API
- Provides a modern, animated, accessible frontend UI
- Includes an analytics dashboard with real-time backend metrics

This project is designed to demonstrate **industry-grade skills across data science, backend engineering, and frontend product polish**.

---

## ✨ Key Features

- 🧠 Machine Learning model for company prediction
- 🔁 Recommendation engine for multiple suggestions
- ⚙️ Flask API with clean endpoints (`/predict`, `/recommend`, `/metrics`)
- 🎨 Futuristic glassmorphism UI (HTML, CSS, JS only)
- ✨ Particle background, parallax tilt, premium animations
- ♿ Accessibility-aware (ARIA, focus states, reduced motion support)
- ⚡ Performance-optimized canvas rendering
- 📊 Analytics dashboard using Chart.js
- 🧩 Modular project structure

---

## 🧱 Project Architecture

```
JobAI/
│
├── api/                # Flask app (routes, API layer)
│   └── app.py
│
├── src/                # Core ML + preprocessing + inference logic
│   ├── data_preprocessing.py
│   ├── model_training.py
│   ├── inference_service.py
│   └── utils.py
│
├── data/
│   ├── raw/             # Synthetic dataset
│   └── processed/
│
├── frontend/           # UI
│   ├── index.html       # Main UI (premium frontend)
│   └── dashboard.html   # Analytics dashboard
│
├── models/             # Saved trained models
│
├── screenshots/        # Project screenshots for README
│
├── requirements.txt
└── README.md
```

---

## 📸 Screenshots

### Main Interface
![Main UI](screenshots/ui-main.png)

### Filled Input Example
![Filled Form](screenshots/ui-filled-form.png)

### Prediction Result
![Prediction](screenshots/ui-prediction.png)

### Recommendations View
![Recommendations](screenshots/ui-recommendations.png)

### Analytics Dashboard
![Dashboard](screenshots/dashboard.png)

### Backend Running
![Backend](screenshots/backend-running.png)

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|-------|----------|--------------|
| POST | `/predict` | Predicts best-fit company |
| POST | `/recommend` | Returns recommended companies |
| GET | `/metrics` | Returns live platform metrics |
| GET | `/` | Serves main frontend |
| GET | `/dashboard` | Serves analytics dashboard |

Example request body:

```json
{
  "city": "bangalore",
  "industry": "it",
  "role": "data scientist",
  "package_lpa": 12,
  "wfh": "yes",
  "applied": "no",
  "application_status": "not_applied",
  "gap_allowed": "yes",
  "source": "linkedin"
}
```

---

## 🛠️ Tech Stack

**Backend & ML**
- Python 3.10+
- Pandas, NumPy
- Scikit-learn
- Flask

**Frontend**
- HTML5
- CSS3 (glassmorphism, animations)
- Vanilla JavaScript
- Chart.js (dashboard)

**Tooling**
- VS Code
- Git & GitHub

---

## 🗄️ Database (Design & Integration)

This project is designed to be **database-ready**. While the current demo can run without persistence, the architecture supports adding a real database for production use.

### Recommended Setup
- **Local development:** SQLite (`jobai.db`)
- **Production-ready options:** PostgreSQL / MySQL

### Example Schema (Proposed)

**users**
| Column | Type | Description |
|-------|------|--------------|
| id | INTEGER (PK) | Unique user id |
| email | TEXT | User email |
| created_at | TIMESTAMP | Account creation time |

**predictions**
| Column | Type | Description |
|-------|------|--------------|
| id | INTEGER (PK) | Record id |
| user_id | INTEGER (FK) | References users.id |
| city | TEXT | User input city |
| role | TEXT | Selected role |
| industry | TEXT | Industry domain |
| package_lpa | REAL | Expected package |
| predicted_company | TEXT | Model output |
| created_at | TIMESTAMP | Prediction time |

**recommendations**
| Column | Type | Description |
|-------|------|--------------|
| id | INTEGER (PK) | Record id |
| prediction_id | INTEGER (FK) | References predictions.id |
| company_name | TEXT | Recommended company |

### Why this matters
This enables:
- User login & history tracking
- Saving past predictions
- Analytics dashboard from real data
- Scalable production deployment

> The current architecture (Flask API + modular services) is intentionally designed to plug in SQLAlchemy or any ORM with minimal changes.

## ⚙️ How to Run Locally

```bash
# Clone the repository
git clone https://github.com/yourusername/jobai-career-intelligence.git
cd jobai-career-intelligence

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the backend
python api\app.py
```

Open in browser:
```
http://127.0.0.1:5000/
```

---

## 🎯 Why This Project Stands Out

This is not a typical notebook-based ML project. It demonstrates:

- End-to-end ML system thinking
- Real backend deployment patterns
- API-driven architecture
- Product-grade frontend polish
- Attention to UX, accessibility, and performance
- Portfolio-ready engineering discipline

---

## 👤 Author

**Tonumay Bhattacharya**  
Aspiring Data Scientist / ML Engineer  

- GitHub: https://github.com/tonumayworkspace-creator/jobai-career-intelligence  
- LinkedIn: https://www.linkedin.com/in/tonumay-bhattacharya-049887365/  

---


