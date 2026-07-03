from apps.resumes.services.parser import extract_section_lines, extract_skills


def test_extract_skills_detects_known_terms():
    text = "Built REST API services with Python, Django, React, MySQL, Pandas, and TensorFlow."

    assert extract_skills(text) == [
        "django",
        "mysql",
        "pandas",
        "python",
        "react",
        "rest api",
        "tensorflow",
    ]


def test_extract_section_lines_reads_named_section():
    text = """
    Education
    B.Tech Computer Science
    Projects
    Resume Analyzer using Django and React
    Experience
    Software Developer Intern
    """

    assert extract_section_lines(text, "projects") == ["Resume Analyzer using Django and React"]

