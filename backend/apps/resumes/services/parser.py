import re
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader


SKILL_KEYWORDS = [
    "python",
    "django",
    "django rest framework",
    "react",
    "javascript",
    "typescript",
    "html",
    "css",
    "bootstrap",
    "tailwind",
    "mysql",
    "postgresql",
    "mongodb",
    "pandas",
    "numpy",
    "tensorflow",
    "keras",
    "scikit-learn",
    "machine learning",
    "deep learning",
    "nlp",
    "data analysis",
    "git",
    "github",
    "docker",
    "aws",
    "azure",
    "rest api",
    "selenium",
    "beautifulsoup",
]


SECTION_ALIASES = {
    "education": [
        r"education",
        r"academic background",
        r"qualification",
        r"qualifications",
        r"studies",
        r"educational qualification",
        r"शिक्षा",
        r"शैक्षणिक योग्यता",
        r"शैक्षणिक पृष्ठभूमि",
    ],
    "projects": [
        r"projects",
        r"project work",
        r"project",
        r"portfolio",
        r"project highlights",
        r"परियोजनाएं",
        r"परियोजना",
        r"प्रोजेक्ट",
        r"प्रोजेक्ट्स",
    ],
    "experience": [
        r"experience",
        r"work history",
        r"employment",
        r"work experience",
        r"professional experience",
        r"internship",
        r"internships",
        r"अनुभव",
        r"कार्य अनुभव",
    ],
    "skills": [
        r"skills",
        r"technical skills",
        r"core competencies",
        r"technologies",
        r"skill set",
        r"knowledge",
        r"learning",
        r"learn",
        r"कौशल",
        r"तकनीकी कौशल",
        r"प्रमुख कौशल",
        r"क्षमताएं",
    ],
}


def _build_alias_pattern(aliases):
    return r"(?:" + r"|".join(re.escape(alias) for alias in aliases) + r")"


SECTION_PATTERNS = {name: _build_alias_pattern(aliases) for name, aliases in SECTION_ALIASES.items()}
ALL_SECTION_BOUNDARIES = _build_alias_pattern([alias for aliases in SECTION_ALIASES.values() for alias in aliases])
BULLET_PREFIX = r"(?:[\u2022#\-\*]\s*)*"


@dataclass
class ParsedResume:
    extracted_text: str
    skills: list[str]
    education: list[str]
    projects: list[str]
    experience: list[str]


def extract_text_from_pdf(file_path):
    """Read text from every available page of a PDF resume."""
    reader = PdfReader(str(file_path))
    page_text = []
    for page in reader.pages:
        page_text.append(page.extract_text() or "")
    return "\n".join(page_text).strip()


def normalize_text(text):
    """Collapse repeated whitespace while preserving readable text."""
    return re.sub(r"\s+", " ", text).strip()


def extract_skills(text):
    """Find known skills from a normalized resume text corpus."""
    lowered = text.lower()
    detected = []
    for skill in SKILL_KEYWORDS:
        pattern = rf"(?<![a-z0-9+#.-]){re.escape(skill)}(?![a-z0-9+#-])"
        if re.search(pattern, lowered):
            detected.append(skill)
    return sorted(set(detected))


def _find_section_header(text, section_pattern):
    header_regex = rf"(?mi)^\s*{BULLET_PREFIX}(?:{section_pattern})\s*(?::|[-–—])?\s*(?P<trailing>.*)$"
    return re.search(header_regex, text, flags=re.IGNORECASE)


def _find_section_boundary(text):
    boundary_regex = rf"(?mi)^\s*{BULLET_PREFIX}(?:{ALL_SECTION_BOUNDARIES})\s*(?::|[-–—])?\s*(?:.*)$"
    return re.search(boundary_regex, text, flags=re.IGNORECASE)


def extract_section_lines(text, section_name):
    """Return likely bullet lines following a resume section heading."""
    section_pattern = SECTION_PATTERNS[section_name]

    match_header = _find_section_header(text, section_pattern)
    if not match_header:
        return []

    trailing_text = (match_header.group("trailing") or "").strip()
    remaining_text = text[match_header.end():]
    if trailing_text:
        remaining_text = f"{trailing_text}\n{remaining_text.lstrip()}"

    boundary_match = _find_section_boundary(remaining_text)
    if boundary_match:
        section_text = remaining_text[: boundary_match.start()]
    else:
        section_text = remaining_text

    raw_lines = re.split(r"(?:\r?\n|;|\u2022|\u25CF|\u25AA|\u2023)+", section_text)
    lines = []
    for line in raw_lines:
        cleaned_line = normalize_text(re.sub(r"^[\s\-\*\#\u2022\u25CF\u25AA\u2023]+", "", line))
        if cleaned_line:
            lines.append(cleaned_line)
    return [line for line in lines if len(line) >= 3][:8]


def parse_resume_pdf(file_input):
    """Extract text and structured resume signals from a PDF file path or file-like object."""
    reader = PdfReader(file_input)
    page_text = []
    for page in reader.pages:
        page_text.append(page.extract_text() or "")
    extracted_text = "\n".join(page_text).strip()

    return ParsedResume(
        extracted_text=extracted_text,
        skills=extract_skills(extracted_text),
        education=extract_section_lines(extracted_text, "education"),
        projects=extract_section_lines(extracted_text, "projects"),
        experience=extract_section_lines(extracted_text, "experience"),
    )