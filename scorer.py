def skill_score(resume_skills, jd_skills):
    if not jd_skills:
        return 0
    return round(
        (len(set(resume_skills) & set(jd_skills)) / len(jd_skills)) * 100,
        2
    )

def final_score(skill_score, semantic_score):
    return round((0.4 * skill_score) + (0.6 * semantic_score), 2)