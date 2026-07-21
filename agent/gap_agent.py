def find_skill_gap(user_skills, required_skills):
    
    missing_skills = []

    for skill in required_skills:
        if skill.lower() not in [s.lower() for s in user_skills]:
            missing_skills.append(skill)

    return missing_skills

