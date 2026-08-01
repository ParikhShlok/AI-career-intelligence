import re


def normalize_heading(line):

    line = line.strip()

    if not line:
        return line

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

        line = line.strip()

        if not line:
            continue

        line = normalize_heading(line)

        line = (
            line.replace("PROFESSIONALSUMMARY", "PROFESSIONAL SUMMARY")
                .replace("PROFESSIONALPROFILE", "PROFESSIONAL PROFILE")
                .replace("CAREEROBJECTIVE", "CAREER OBJECTIVE")
                .replace("WORKEXPERIENCE", "WORK EXPERIENCE")
                .replace("EXPERIENCE&PROJECTS", "EXPERIENCE & PROJECTS")
                .replace("EXPERIENCEANDPROJECTS", "EXPERIENCE & PROJECTS")
        )

        line = line.replace("•", "")
        line = line.replace("▸", "")

        line = re.sub(r"\s+", " ", line)

        lines.append(line)

    return "\n".join(lines)