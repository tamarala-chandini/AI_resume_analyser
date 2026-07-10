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
