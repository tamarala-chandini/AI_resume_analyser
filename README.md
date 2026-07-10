# ResumeAI — AI Resume Analyzer & Interview Coach

An AI-powered web application that analyzes resumes, matches them against job descriptions, generates improvement plans, and coaches users through mock interviews — built with Flask, SQLite, and Google's Gemini API.

Live Demo:https://resumeai-7j9b.onrender.com

## Features

- 📄 PDF resume upload with validation and secure file handling
- 🤖 AI-powered resume analysis: strengths, weaknesses, ATS score, missing skills
- 🎯 Job description keyword matching (rule-based, no AI cost)
- ✍️ AI resume bullet-point rewriting and skills gap roadmap
- 🗣️ AI interview coach with HR/technical questions and scored feedback
- 📊 Dashboard with Chart.js visualizations
- 🗂️ Analysis history stored in SQLite
- 📥 Downloadable PDF reports
- 🐳 Docker support, deployable to Render

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript, Jinja2 templates, Chart.js
- **Backend:** Python, Flask
- **Database:** SQLite
- **AI:** Google Gemini API (`google-genai`)
- **PDF processing:** pdfplumber (read), fpdf2 (write)
- **Deployment:** Docker, Render, Gunicorn

## Project Structure
resumeai/
├── services/           # Business logic (PDF, AI, DB, matching, reports, interview)
├── templates/          # Jinja2 HTML templates
├── static/             # CSS and JS
├── uploads/             # Uploaded resumes (gitignored)
├── database/            # SQLite database (gitignored)
├── app.py               # Flask application entry point
├── requirements.txt
├── Dockerfile
└── render.yaml
## Local Setup

bash
git clone <your-repo-url>
cd resumeai
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
cp .env.example .env       # then add your real GEMINI_API_KEY and SECRET_KEY
python app.py


Visit http://127.0.0.1:5000

Get a free Gemini API key at https://aistudio.google.com/

## Docker

bash
docker build -t resumeai .
docker run -p 5000:5000 --env-file .env resumeai
## Deployment (Render)

1. Push this repo to GitHub
2. Create a new Web Service on [Render](https://render.com), connecting your repo
3. Render auto-detects render.yaml
4. Add your GEMINI_API_KEY in the Render dashboard's environment variables
5. Deploy
