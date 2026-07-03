import random
import pandas as pd

roles = [
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "ML Engineer",
    "Data Analyst",
    "DevOps Engineer"
]

data = []

for _ in range(3000):

    cgpa = round(random.uniform(5.5, 10), 2)

    skills = random.randint(2, 15)

    projects = random.randint(0, 8)

    internship = random.randint(0, 1)

    certifications = random.randint(0, 8)

    dsa = random.randint(1, 10)

    communication = random.randint(1, 10)

    score = (
        cgpa * 8
        + skills * 5
        + projects * 6
        + internship * 15
        + certifications * 3
        + dsa * 4
        + communication * 4
    )

    employability = 1 if score > 120 else 0

    if skills >= 12:
        role = "Full Stack Developer"

    elif skills >= 10 and projects >= 4:
        role = "Backend Developer"

    elif skills >= 9 and dsa >= 8:
        role = "ML Engineer"

    elif communication >= 8:
        role = "Data Analyst"

    else:
        role = random.choice(roles)

    salary = round(
        3
        + cgpa * 0.5
        + skills * 0.4
        + projects * 0.6
        + internship * 1.5
        + certifications * 0.3,
        2,
    )

    data.append(
        [
            cgpa,
            skills,
            projects,
            internship,
            certifications,
            dsa,
            communication,
            employability,
            role,
            salary,
        ]
    )

df = pd.DataFrame(
    data,
    columns=[
        "cgpa",
        "skills",
        "projects",
        "internship",
        "certifications",
        "dsa",
        "communication",
        "employability",
        "role",
        "salary",
    ],
)

df.to_csv("career_dataset.csv", index=False)

print("Dataset Generated Successfully")
print(df.head())
print("Total Records:", len(df))