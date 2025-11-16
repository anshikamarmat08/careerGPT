def normalize(s: str):
    return s.strip().capitalize()

def compute_match(resume_skills, jd_required, jd_preferred=None):
    jd_preferred = jd_preferred or []

    # Normalize
    resume_set = {normalize(s) for s in resume_skills}
    required_norm = [normalize(s) for s in jd_required]
    preferred_norm = [normalize(s) for s in jd_preferred]

    matched = [s for s in required_norm if s in resume_set]
    missing = [s for s in required_norm if s not in resume_set]

    total = len(required_norm) or 1
    match_score = round((len(matched) / total) * 100, 2)

    recommendations = []
    if missing:
        recommendations.append(f"Add projects or skills for: {', '.join(missing)}")

    if "Git" in required_norm and "Git" not in resume_set:
        recommendations.append("Mention Git usage: branching, PRs, commits.")

    return {
        "match_score": match_score,
        "matched_skills": matched,
        "missing_skills": missing,
        "recommendations": recommendations
    }
