from .role_skills import ROLE_SKILLS

def analyze_skill_gap(user_skills, role):

    required = ROLE_SKILLS.get(role, [])

    user = [skill.lower() for skill in user_skills]

    matched = []

    missing = []

    for skill in required:

        if skill.lower() in user:
            matched.append(skill)
        else:
            missing.append(skill)

    percentage = 0

    if required:
        percentage = int(len(matched) / len(required) * 100)

    return {

        "role": role,

        "matched_skills": matched,

        "missing_skills": missing,

        "match_percentage": percentage

    }