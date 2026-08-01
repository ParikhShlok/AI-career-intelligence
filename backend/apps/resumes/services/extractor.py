import re

SKILL_KEYWORDS = [

    # Languages
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "bash",
    "sql",

    # Frontend
    "html",
    "css",
    "react",
    "next.js",
    "tailwind",

    # Backend
    "django",
    "flask",
    "node.js",
    "express",

    # Database
    "mysql",
    "postgresql",
    "mongodb",
    "sqlite",

    # AI
    "tensorflow",
    "keras",
    "pytorch",
    "numpy",
    "pandas",

    # Cyber Security
    "kali linux",
    "nmap",
    "wireshark",
    "metasploit",
    "burp suite",
    "osint",
    "tcp/ip",
    "dns",
    "http",
    "https",
    "threat modelling",
    "incident response",
    "ethical hacking",
    "vulnerability assessment",
    "api security",

    # DevOps
    "git",
    "github",
    "docker",
    "aws",
    "azure",
    "linux",
    "windows",

    # Hardware
    "arduino",

]


def clean_text(text):
    text = re.sub(r"[•▪►●■]", "\n", text)
    text = re.sub(r"\t+", " ", text)
    text = re.sub(r"\r", "", text)
    text = re.sub(r" +", " ", text)
    return text


def unique(items):
    seen = set()
    result = []

    for item in items:
        item = item.strip()

        if not item:
            continue

        key = item.lower()

        if key not in seen:
            seen.add(key)
            result.append(item)

    return result
