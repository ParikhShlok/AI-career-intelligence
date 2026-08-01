import re

SECTION_HEADERS = {
    "skills": [
        "skills",
        "technical skills",
        "key skills",
    ],

    "education": [
        "education",
        "academic qualifications",
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "experience & projects",
    ],

    "projects": [
        "projects",
        "personal projects",
    ],

    "certifications": [
        "certifications",
        "certificates",
        "courses",
        "training",
    ],

    "achievements": [
        "achievements",
        "awards",
    ],
}

def normalize_heading(text):

    text = text.lower().strip()

    text = re.sub(r"\s+", " ", text)

    if re.fullmatch(r"(?:[a-z]\s+){2,}[a-z]", text):
        text = text.replace(" ", "")

    return text

def split_sections(text):

    sections = {}

    current = None

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        heading = normalize_heading(line)

        found = False

        for section, headers in SECTION_HEADERS.items():

            if heading in headers:

                current = section
                sections[current] = []

                found = True
                break

        if found:
            continue

        if current:
            sections[current].append(line)

    return sections