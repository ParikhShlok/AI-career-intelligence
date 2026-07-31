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


SECTION_PATTERNS = {
    "education": r"(?:education|academic background|qualification)",
    "projects": r"(?:projects|project work|portfolio)",
    "experience": r"(?:experience|work history|employment|internship)",
}

ALL_SECTION_BOUNDARIES = (
    r"education|academic background|qualification|"
    r"projects|project work|portfolio|"
    r"experience|work history|employment|internship|"
    r"skills|technical skills|core competencies|technologies|"
    r"certifications|courses|credentials|"
    r"languages|achievements|awards|interests|hobbies|"
    r"summary|profile|objective"
)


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


def extract_section_lines(text, section_name):
    """Return likely bullet lines following a resume section heading."""
    section_pattern = SECTION_PATTERNS[section_name]
    next_patterns = [pat for key, pat in SECTION_PATTERNS.items() if key != section_name]
    
    # We want to match headers that look like section titles.
    # Typically: start of line, optional bullets/spaces, the section keyword(s), optional colon, followed by newline.
    # We use a lookahead for the next section heading.
    boundary_pattern = rf"(?:^|\n)\s*(?:[•#\-\*]\s*)*(?:(?:{'|'.join(next_patterns)})|{ALL_SECTION_BOUNDARIES})\s*(?::)?\s*(?:\n|$)"
    
    # Locate the header of the current section
    header_regex = rf"(?:^|\n)\s*(?:[•#\-\*]\s*)*(?:{section_pattern})\s*(?::)?\s*\n"
    
    match_header = re.search(header_regex, text, flags=re.IGNORECASE)
    if not match_header:
        # Fallback: maybe no newline after the header (e.g. colon followed by text on same line)
        header_regex_fallback = rf"(?:^|\n)\s*(?:[•#\-\*]\s*)*(?:{section_pattern})\s*:\s*"
        match_header = re.search(header_regex_fallback, text, flags=re.IGNORECASE)
        if not match_header:
            return []
            
    start_pos = match_header.end()
    
    # Search for the next boundary starting from start_pos
    remaining_text = text[start_pos:]
    boundary_match = re.search(boundary_pattern, remaining_text, flags=re.IGNORECASE)
    
    if boundary_match:
        section_text = remaining_text[:boundary_match.start()]
    else:
        section_text = remaining_text
        
    raw_lines = re.split(r"[\n;•]+", section_text)
    lines = [normalize_text(line.strip(" -\t")) for line in raw_lines]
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

