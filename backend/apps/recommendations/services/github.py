import requests
import logging

logger = logging.getLogger(__name__)

FALLBACK_REPOS = {
    "python": [
        {"name": "awesome-python", "html_url": "https://github.com/vinta/awesome-python", "description": "A curated list of awesome Python frameworks, libraries, software and resources.", "stargazers_count": 210000},
        {"name": "cpython", "html_url": "https://github.com/python/cpython", "description": "The Python programming language implementation.", "stargazers_count": 62000}
    ],
    "django": [
        {"name": "django", "html_url": "https://github.com/django/django", "description": "The Web framework for perfectionists with deadlines.", "stargazers_count": 78000},
        {"name": "awesome-django", "html_url": "https://github.com/wsvincent/awesome-django", "description": "A curated list of awesome Django apps, projects, and resources.", "stargazers_count": 7000}
    ],
    "react": [
        {"name": "react", "html_url": "https://github.com/facebook/react", "description": "The library for web and native user interfaces.", "stargazers_count": 224000},
        {"name": "awesome-react", "html_url": "https://github.com/enaqx/awesome-react", "description": "A collection of awesome things regarding React ecosystem.", "stargazers_count": 60000}
    ],
    "javascript": [
        {"name": "javascript-algorithms", "html_url": "https://github.com/trekhleb/javascript-algorithms", "description": "Algorithms and data structures implemented in JavaScript.", "stargazers_count": 182000},
        {"name": "clean-code-javascript", "html_url": "https://github.com/ryanmcdermott/clean-code-javascript", "description": "Clean Code concepts adapted for JavaScript.", "stargazers_count": 92000}
    ],
    "typescript": [
        {"name": "typescript", "html_url": "https://github.com/microsoft/TypeScript", "description": "TypeScript is a superset of JavaScript that compiles to clean JavaScript.", "stargazers_count": 99000},
        {"name": "awesome-typescript", "html_url": "https://github.com/dzharii/awesome-typescript", "description": "A collection of awesome TypeScript resources.", "stargazers_count": 4000}
    ],
    "mysql": [
        {"name": "awesome-mysql", "html_url": "https://github.com/shlomi-noach/awesome-mysql", "description": "A curated list of awesome MySQL software, libraries and resources.", "stargazers_count": 3000}
    ],
    "postgresql": [
        {"name": "postgres", "html_url": "https://github.com/postgres/postgres", "description": "PostgreSQL database server.", "stargazers_count": 14000}
    ],
    "mongodb": [
        {"name": "mongo", "html_url": "https://github.com/mongodb/mongo", "description": "The MongoDB Database system.", "stargazers_count": 26000}
    ],
    "pandas": [
        {"name": "pandas", "html_url": "https://github.com/pandas-dev/pandas", "description": "Flexible and powerful data analysis / manipulation library for Python.", "stargazers_count": 42000}
    ],
    "numpy": [
        {"name": "numpy", "html_url": "https://github.com/numpy/numpy", "description": "The fundamental package for scientific computing with Python.", "stargazers_count": 27000}
    ],
    "tensorflow": [
        {"name": "tensorflow", "html_url": "https://github.com/tensorflow/tensorflow", "description": "An Open Source Machine Learning Framework for Everyone.", "stargazers_count": 183000}
    ],
    "keras": [
        {"name": "keras", "html_url": "https://github.com/keras-team/keras", "description": "Deep Learning for humans.", "stargazers_count": 61000}
    ],
    "scikit-learn": [
        {"name": "scikit-learn", "html_url": "https://github.com/scikit-learn/scikit-learn", "description": "Machine learning in Python.", "stargazers_count": 59000}
    ],
    "docker": [
        {"name": "awesome-docker", "html_url": "https://github.com/veggiemonk/awesome-docker", "description": "A curated list of Docker resources and projects.", "stargazers_count": 29000}
    ],
    "git": [
        {"name": "git-flight-manual", "html_url": "https://github.com/k88hudson/git-flight-manual", "description": "Flight manual for git.", "stargazers_count": 38000}
    ]
}

def get_github_recommendations(skill, limit=3):
    skill_lower = skill.strip().lower()
    headers = {
        "User-Agent": "AI-Career-Intelligence-Agent"
    }
    url = f"https://api.github.com/search/repositories?q={skill_lower}&sort=stars&order=desc"
    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()
            items = data.get("items", [])
            repos = []
            for item in items[:limit]:
                repos.append({
                    "name": item.get("name"),
                    "html_url": item.get("html_url"),
                    "description": item.get("description") or "No description available.",
                    "stargazers_count": item.get("stargazers_count", 0)
                })
            if repos:
                return repos
        else:
            logger.warning(f"GitHub API returned status code {response.status_code}")
    except Exception as e:
        logger.error(f"GitHub API request failed: {e}")
        
    # Fallback if request failed or empty
    return FALLBACK_REPOS.get(skill_lower, [
        {
            "name": f"awesome-{skill_lower}",
            "html_url": f"https://github.com/search?q={skill_lower}",
            "description": f"Curated list of awesome resources and projects about {skill}.",
            "stargazers_count": 1000
        }
    ])[:limit]
