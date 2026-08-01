print(__file__)
from .parser import extract_text_from_pdf
from .parser_resume import parse_resume


def process_resume(resume):

    text = extract_text_from_pdf(resume.resume_file.path)
    result = parse_resume(text)
    resume.extracted_text = text
    resume.skills = result.get("skills", [])
    resume.education = result.get("education", [])
    resume.experience = result.get("experience", [])
    resume.projects = result.get("projects", [])
    resume.certifications = result.get("certifications", [])
    resume.summary = result.get("summary", "")
    resume.achievements = result.get("achievements", [])
    resume.score = result.get("score", 0)
    resume.suggestions = result.get("suggestions", [])

    print("========== RESULT ==========")
    print(result["experience"])
    print(result["projects"])

    resume.experience = result.get("experience", [])
    resume.projects = result.get("projects", [])

    print("========== SAVING ==========")
    print(resume.experience)
    print(resume.projects)

    resume.save()

    return result