print("PARSER FILE:", __file__)
import re
SECTION_HEADERS = {
    "SKILLS": "skills",
    "CERTIFICATIONS": "certifications",
    "COURSES": "courses",
    "PROFESSIONAL SUMMARY": "summary",
    "EXPERIENCE & PROJECTS": "experience_projects",
    "WORK EXPERIENCE": "experience_projects",
    "PROFESSIONAL EXPERIENCE": "experience_projects",
    "EXPERIENCE": "experience_projects",
    "PROJECTS": "experience_projects",
    "PROJECT EXPERIENCE": "experience_projects",
    "PROJECTS & EXPERIENCE": "experience_projects",
    "EDUCATION": "education",
    "ACHIEVEMENTS": "achievements",
}

SKILL_KEYWORDS = [
    "JavaScript",
    "Python",
    "HTML",
    "CSS",
    "SQL",
    "GitHub",
    "Git",
    "Java",
    "C",
    "C++",
    "Kali Linux",
    "Linux",
    "Windows",
    "Arduino",
    "Nmap",
    "Wireshark",
    "Metasploit",
    "Burp Suite",
    "OSINT",
    "Bash",
    "Assembly",
    "API Security",
    "Ethical Hacking",
    "Threat Modelling",
    "Incident Response",
    "Vulnerability Assessment",
]

def normalize_heading(line):
    line = line.strip()

    if not line:
        return ""

    line = (
        line.replace("•", "")
            .replace("▸", "")
            .replace("\t", " ")
    )

    line = re.sub(r"\s+", " ", line)

    line = (
        line.replace("PROFESSIONALSUMMARY", "PROFESSIONAL SUMMARY")
            .replace("EXPERIENCE&PROJECTS", "EXPERIENCE & PROJECTS")
            .replace("EXPERIENCE& PROJECTS", "EXPERIENCE & PROJECTS")
            .replace("EXPERIENCE &PROJECTS", "EXPERIENCE & PROJECTS")
            .replace("Q & A", "Q&A")
    )

    words = []
    current = []

    for token in line.split():

        if len(token) == 1:
            current.append(token)

        else:
            if current:
                words.append("".join(current))
                current = []

            words.append(token)

    if current:
        words.append("".join(current))

    return " ".join(words).upper()


def clean_text(text):
    lines = []

    for line in text.splitlines():

        line = normalize_heading(line)

        line = line.strip()

        if not line:
            continue

        line = re.sub(r"\s+", " ", line)

        lines.append(line)

    return "\n".join(lines)


def normalize_section_heading(line):
    heading = line.upper()
    heading = heading.replace("&", " & ")
    heading = heading.replace("PROFESSIONALSUMMARY", "PROFESSIONAL SUMMARY")
    heading = heading.replace("EXPERIENCE&PROJECTS", "EXPERIENCE & PROJECTS")
    heading = heading.replace("EXPERIENCE& PROJECTS", "EXPERIENCE & PROJECTS")
    heading = heading.replace("EXPERIENCE &PROJECTS", "EXPERIENCE & PROJECTS")
    heading = heading.replace("PROJECTS& EXPERIENCE", "PROJECTS & EXPERIENCE")
    heading = re.sub(r"[^A-Z0-9& ]+", " ", heading)
    heading = re.sub(r"\s+", " ", heading).strip()
    return heading


def split_sections(text):

    sections = {}
    current = None

    for raw_line in text.split("\n"):
        line = raw_line.strip()

        if not line:
            continue

        heading = normalize_section_heading(line)
        found = False

        for header in SECTION_HEADERS:
            if header in heading:
                current = SECTION_HEADERS[header]
                sections[current] = []
                found = True
                break

        if found:
            continue

        if current:
            sections[current].append(line)

    return sections


def parse_skills(text):

    text = text.upper()

    matches = []

    for skill in SKILL_KEYWORDS:

        pattern = r"\b" + re.escape(skill.upper()) + r"\b"

        match = re.search(pattern, text)

        if match:
            matches.append((match.start(), skill))

    matches.sort(key=lambda x: x[0])

    skills = []

    seen = set()

    for _, skill in matches:
        if skill not in seen:
            skills.append(skill)
            seen.add(skill)

    return skills


def parse_education(section_lines):

    education = []

    i = 0

    while i < len(section_lines):

        line = section_lines[i]

        if (
            "ENGINEERING" in line
            or "DIPLOMA" in line
            or "BACHELOR" in line
            or "MASTER" in line
        ):

            degree = line

            college = ""
            years = ""

            if i + 1 < len(section_lines):
                college = section_lines[i + 1]

            if i + 2 < len(section_lines):
                if re.search(r"\d{4}", section_lines[i + 2]):
                    years = section_lines[i + 2]

            entry = degree

            if college:
                entry += " — " + college

            if years:
                entry += f" ({years})"

            education.append(entry)

        i += 1

    return education

def parse_certifications(section_lines):

    certs = []

    i = 0

    while i < len(section_lines):

        line = section_lines[i]

        if line in ["COURSES", "PROFESSIONAL SUMMARY"]:
            break

        if (
            "SKILLSBUILD" in line
            or line == "ISRO"
            or line == "LEARNVERN"
            or "FORAGE" in line
        ):

            if i + 1 < len(section_lines):
                certs.append(
                    line + " - " + section_lines[i + 1]
                )
                i += 2
                continue

        elif (
            "CERTIFICATE" in line
            or "BADGE" in line
        ):
            certs.append(line)

        i += 1

    return certs

def parse_achievements(section_lines):
    achievements = []

    for line in section_lines:
        line = line.strip()

        if len(line) > 3:
            achievements.append(line)

    return achievements

def parse_summary(section_lines):
    return " ".join(section_lines).strip()

def parse_experience_and_projects(lines):

    experiences = []
    projects = []

    org_keywords = [
        "FORAGE",
        "INDEPENDENT STUDY",
        "SELF-DIRECTED PROJECTS",
        "IOT TRAINING PROGRAM",
    ]

    i = 0

    while i < len(lines):

        # Find organization
        if not any(k in lines[i] for k in org_keywords):
            i += 1
            continue

        organization = lines[i]
        title = lines[i-1] if i > 0 else ""

        i += 1

        duration = ""

        if (
            i < len(lines)
            and (
                re.search(r"\d{4}", lines[i])
                or "PRESENT" in lines[i]
                or "DAY" in lines[i]
            )
        ):
            duration = lines[i]
            i += 1

        description = []

        while i < len(lines):

            # next organization starts
            if any(k in lines[i] for k in org_keywords):
                break

            # next job title starts
            if (
                i + 1 < len(lines)
                and any(k in lines[i+1] for k in org_keywords)
            ):
                break

            description.append(lines[i])
            i += 1

        entry = {
            "title": title,
            "organization": organization,
            "duration": duration,
            "description": description,
        }

        if (
            "SELF-DIRECTED" in organization
            or "INDEPENDENT STUDY" in organization
        ):
            projects.append(entry)
        else:
            experiences.append(entry)

    return experiences, projects

def parse_resume(text):

    cleaned_text = clean_text(text)

    sections = split_sections(cleaned_text)

    skills = parse_skills(cleaned_text)

    education = parse_education(
        sections.get("education", [])
    )

    certifications = parse_certifications(
        sections.get("certifications", [])
    )

    summary = parse_summary(sections.get("summary", []))
    achievements = parse_achievements(sections.get("achievements", []))

    experiences, projects = parse_experience_and_projects(
        sections.get("experience_projects", [])
    )

    score, suggestions = calculate_score(
        skills,
        education,
        experiences,
        projects,
        certifications,
        summary,
        achievements,
    )

    return {
    "skills": skills,
    "education": education,
    "experience": experiences,
    "projects": projects,
    "certifications": certifications,
    "summary": summary,
    "achievements": achievements,
    "score": score,
    "suggestions": suggestions,
    }

def calculate_score(
    skills,
    education,
    experiences,
    projects,
    certifications,
    summary,
    achievements,
):

    score = 0
    suggestions = []

    score += min(len(skills), 25)
    score += min(len(certifications) * 2, 15)
    score += min(len(experiences) * 10, 20)
    score += min(len(projects) * 10, 20)
    score += 10 if education else 0
    score += 5 if summary else 0
    score += min(len(achievements) * 2, 5)

    if len(skills) < 10:
        suggestions.append("Add more technical skills.")

    if len(projects) < 2:
        suggestions.append("Include more real-world projects.")

    if len(experiences) < 1:
        suggestions.append("Add internship or work experience.")

    if not education:
        suggestions.append("Improve education section.")

    if score >= 90:
        suggestions = ["Excellent Resume! 🎉"]

    return min(score, 100), suggestions
