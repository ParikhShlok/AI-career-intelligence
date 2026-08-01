from pypdf import PdfReader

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


def extract_text_from_pdf(pdf_path):
    """
    Reads a PDF and returns all text.
    """

    reader = PdfReader(pdf_path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)

    return text.strip()