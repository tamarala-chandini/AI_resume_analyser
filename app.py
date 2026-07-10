import os
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
from werkzeug.utils import secure_filename
from services.pdf_service import extract_text_from_pdf
from services.ai_service import analyze_resume
from services.matching_service import compare_resume_to_job
from services.report_service import generate_pdf_report
from services.interview_service import generate_questions, evaluate_answer
from services.improvement_service import generate_improvement_plan
from services import db_service
import json

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE_MB = 5

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE_MB * 1024 * 1024
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-only-change-this-in-production')

db_service.init_db()


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def home():
    return render_template(
        'index.html',
        page_title="ResumeAI - Home",
        tagline="Upload your resume and get instant AI-powered feedback to land your dream job."
    )


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'GET':
        return render_template('upload.html')

    if 'resume' not in request.files:
        return render_template('upload.html', error="No file part in the request.")

    file = request.files['resume']
    job_description = request.form.get('job_description', '').strip()

    if file.filename == '':
        return render_template('upload.html', error="No file selected. Please choose a PDF.")

    if not allowed_file(file.filename):
        return render_template('upload.html', error="Invalid file type. Only PDF files are allowed.")

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    text_success, text_result = extract_text_from_pdf(filepath)
    if not text_success:
        return render_template('upload.html', error=text_result)

    ai_success, ai_result = analyze_resume(text_result)
    if not ai_success:
        return render_template('results.html', filename=filename, error=ai_result)

    analysis_id = db_service.save_analysis(filename, ai_result.get('ats_score', 0), ai_result, text_result)

    job_match = None
    if job_description:
        job_match = compare_resume_to_job(text_result, job_description)

    flash("Resume analyzed successfully!", "success")

    return render_template(
        'results.html',
        filename=filename,
        analysis=ai_result,
        analysis_id=analysis_id,
        job_match=job_match
    )


@app.route('/history')
def history():
    records = db_service.get_all_analyses()
    return render_template('history.html', records=records)


@app.route('/history/<int:analysis_id>')
def view_history(analysis_id):
    record = db_service.get_analysis_by_id(analysis_id)
    if not record:
        return render_template('404.html'), 404

    analysis = json.loads(record['analysis_json'])
    return render_template(
        'results.html',
        filename=record['filename'],
        analysis=analysis,
        analysis_id=analysis_id,
        job_match=None
    )


@app.route('/download/<int:analysis_id>')
def download_report(analysis_id):
    record = db_service.get_analysis_by_id(analysis_id)
    if not record:
        return render_template('404.html'), 404

    analysis = json.loads(record['analysis_json'])
    output_path = os.path.join('uploads', f"report_{analysis_id}.pdf")
    generate_pdf_report(record['filename'], record['ats_score'], analysis, output_path)

    return send_file(
        output_path,
        as_attachment=True,
        download_name=f"ResumeAI_Report_{record['filename']}.pdf"
    )


@app.route('/interview', methods=['GET', 'POST'])
def interview():
    if request.method == 'GET':
        return render_template('interview.html')

    role = request.form.get('role', '').strip()
    if not role:
        return render_template('interview.html', error="Please enter a target role.")

    success, result = generate_questions(role)
    if not success:
        return render_template('interview.html', error=result)

    return render_template('interview.html', questions=result)


@app.route('/interview/answer', methods=['POST'])
def interview_answer():
    question = request.form.get('question', '').strip()
    answer = request.form.get('answer', '').strip()

    if not question or not answer:
        return render_template('interview_feedback.html', error="Missing question or answer.")

    success, result = evaluate_answer(question, answer)
    if not success:
        return render_template('interview_feedback.html', error=result)

    return render_template(
        'interview_feedback.html',
        question=question,
        answer=answer,
        feedback=result
    )


@app.route('/improve/<int:analysis_id>', methods=['POST'])
def improve(analysis_id):
    target_role = request.form.get('target_role', '').strip()
    record = db_service.get_analysis_by_id(analysis_id)

    if not record:
        return render_template('404.html'), 404
    if not target_role:
        return render_template('improve.html', error="Please enter a target role.", target_role="")
    if not record['resume_text']:
        return render_template('improve.html', error="This older report has no saved resume text. Please re-upload the resume.", target_role=target_role)

    success, result = generate_improvement_plan(record['resume_text'], target_role)
    if not success:
        return render_template('improve.html', error=result, target_role=target_role)

    return render_template('improve.html', plan=result, target_role=target_role)


@app.route('/dashboard')
def dashboard():
    data = db_service.get_dashboard_data()
    return render_template('dashboard.html', data=data)


@app.errorhandler(404)
def not_found_error(e):
    return render_template('404.html'), 404


@app.errorhandler(413)
def file_too_large(e):
    flash("File is too large. Maximum allowed size is 5MB.", "error")
    return redirect(url_for('upload'))


@app.errorhandler(500)
def internal_error(e):
    return render_template('500.html'), 500


if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    app.run(debug=debug_mode)