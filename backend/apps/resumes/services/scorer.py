def calculate_resume_score(resume):
    score = 0
    suggestions = []

    # Skills (40)
    if len(resume.skills) >= 8:
        score += 40
    else:
        score += len(resume.skills) * 5
        suggestions.append("Learn more technical skills.")

    # Projects (20)
    if len(resume.projects) >= 2:
        score += 20
    elif len(resume.projects) == 1:
        score += 10
        suggestions.append("Add one more project.")
    else:
        suggestions.append("Build some projects.")

    # Experience (20)
    if len(resume.experience) >= 1:
        score += 20
    else:
        suggestions.append("Gain internship or work experience.")

    # Certifications (10)
    if len(resume.certifications) >= 1:
        score += 10
    else:
        suggestions.append("Earn a certification.")

    # Education (10)
    if len(resume.education) >= 1:
        score += 10
    else:
        suggestions.append("Add your education details.")

    return {
        "score": score,
        "suggestions": suggestions,
    }