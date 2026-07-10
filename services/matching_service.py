import re

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "is", "are", "was", "were",
    "be", "been", "being", "to", "of", "in", "on", "at", "for", "with",
    "by", "from", "as", "this", "that", "these", "those", "it", "its",
    "we", "you", "your", "our", "will", "can", "should", "must", "have",
    "has", "had", "not", "all", "any", "who", "what", "which", "their"
}


def extract_keywords(text):
    words = re.findall(r'\b[a-zA-Z][a-zA-Z0-9+#.]{1,}\b', text.lower())
    return {w for w in words if w not in STOPWORDS and len(w) > 2}


def compare_resume_to_job(resume_text, job_description):
    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(job_description)

    matched = resume_keywords & jd_keywords
    missing = jd_keywords - resume_keywords

    match_percent = round((len(matched) / len(jd_keywords)) * 100) if jd_keywords else 0

    suggestions = []
    if missing:
        top_missing = sorted(missing)[:8]
        suggestions.append(
            "Consider adding these relevant keywords/skills if genuinely applicable to you: "
            + ", ".join(top_missing)
        )
    if match_percent < 50:
        suggestions.append("Your resume's overlap with this job description is low — tailor your Skills and Experience sections more closely to the role.")

    return {
        "match_percent": match_percent,
        "matched_keywords": sorted(matched),
        "missing_keywords": sorted(missing),
        "suggestions": suggestions
    }