from fpdf import FPDF


def generate_pdf_report(filename, ats_score, analysis, output_path):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "ResumeAI Analysis Report", ln=True)

    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, f"File: {filename}", ln=True)
    pdf.cell(0, 8, f"ATS Score: {ats_score}/100", ln=True)
    pdf.ln(5)

    def write_section(title, content):
        pdf.set_font("Helvetica", "B", 13)
        pdf.multi_cell(0, 8, title)
        pdf.set_font("Helvetica", "", 10)
        if isinstance(content, list):
            for item in content:
                pdf.multi_cell(0, 6, f"- {item}")
        else:
            pdf.multi_cell(0, 6, str(content))
        pdf.ln(3)

    write_section("Professional Summary", analysis.get("professional_summary", ""))
    write_section("Strengths", analysis.get("strengths", []))
    write_section("Weaknesses", analysis.get("weaknesses", []))
    write_section("Missing Skills", analysis.get("missing_skills", []))
    write_section("Improvement Suggestions", analysis.get("improvement_suggestions", []))
    write_section("Recommended Projects", analysis.get("recommended_projects", []))
    write_section("Recommended Certifications", analysis.get("recommended_certifications", []))
    write_section("Recommended Technical Skills", analysis.get("recommended_technical_skills", []))
    write_section("HR Interview Questions", analysis.get("hr_interview_questions", []))
    write_section("Technical Interview Questions", analysis.get("technical_interview_questions", []))

    pdf.output(output_path)
    return output_path