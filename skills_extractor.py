import re

def extract_skills(text, skills_db):
    text = text.lower()

    skills_found = []

    for skill in skills_db:
        if re.search(r'\b' + re.escape(skill.lower()) + r'\b', text):
            skills_found.append(skill.lower())

    return list(set(skills_found))