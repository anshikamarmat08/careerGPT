def run_full_pipeline(resume_text, jd_text):
    from core.services.resume_service import resume_rewrite
    from core.services.jd_service import jd_analyze
    from core.services.match_service import compute_match
    from core.services.interview_service import generate_interview_questions

    jd = jd_analyze(jd_text)
    resume = resume_rewrite(resume_text)

    resume_skills = [s["skill"] for s in resume["extracted_skills"]]
    jd_required = [s["skill"] if isinstance(s, dict) else s for s in jd["required_skills"]]

    match = compute_match(resume_skills, jd_required, jd.get("preferred_skills", []))
    interview = generate_interview_questions(resume_text, jd_text)

    return {
        "resume": resume,
        "jd": jd,
        "match": match,
        "interview": interview
    }
