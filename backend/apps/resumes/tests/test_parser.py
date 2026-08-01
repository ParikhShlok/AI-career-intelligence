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


def test_extract_section_lines_handles_mid_sentence_keywords():
    text = """
    Education
    B.S. in Computer Science - Relevant Courses: Algorithms, Databases
    Projects
    Resume Analyzer using Django and React - a project built during my education at college.
    Also developed a Web Scraper using Python.
    """

    assert extract_section_lines(text, "education") == ["B.S. in Computer Science - Relevant Courses: Algorithms, Databases"]
    assert extract_section_lines(text, "projects") == [
        "Resume Analyzer using Django and React - a project built during my education at college.",
        "Also developed a Web Scraper using Python.",
    ]


def test_extract_section_lines_supports_non_english_headers():
    text = """
    शिक्षा
    B.Tech Computer Science
    परियोजनाएं
    Resume Parser built with Django and React
    अनुभव
    Software Engineer Intern
    """

    assert extract_section_lines(text, "education") == ["B.Tech Computer Science"]
    assert extract_section_lines(text, "projects") == ["Resume Parser built with Django and React"]
    assert extract_section_lines(text, "experience") == ["Software Engineer Intern"]