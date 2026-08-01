import re
SECTION_HEADERS = {
    "skills":[
        "skills",
        "technical skills",
        "core skills",
        "key skills",
    ],

    "education":[
        "education",
        "academic",
        "academic qualifications",
        "qualification",
        "qualifications",
    ],

    "experience":[
        "experience",
        "work experience",
        "professional experience",
        "experience & projects",
        "professional summary",
    ],

    "projects":[
        "projects",
        "academic projects",
        "personal projects",
    ],

    "certifications":[
        "certifications",
        "certificates",
        "courses",
        "training",
    ]
}

def normalize_heading(text):
    text = text.strip().lower()
    text = re.sub(r"\s+", " ", text)

    if re.fullmatch(r"(?:[a-z]\s+){2,}[a-z]", text):
        text = text.replace(" ", "")

    return text

def parse_sections(text):

    lines = [line.strip() for line in text.splitlines()]

    sections = {
        "skills": [],
        "education": [],
        "experience": [],
        "projects": [],
        "certifications": [],
    }

    current = None

    for line in lines:

        if not line:
            continue

        lower = normalize_heading(line)

        found = False

        for section, headers in SECTION_HEADERS.items():

            if lower in headers:

                current = section

                found = True

                break

        if found:
            continue

        if current:
            sections[current].append(line)

    return sections