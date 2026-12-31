"""Evidence-first skill matching for personal learning."""

import re
from sklearn.feature_extraction.text import TfidfVectorizer

SKILLS = {
    "Python": ["python", "পাইথন"],
    "SQL": ["sql", "postgresql", "mysql", "এসকিউএল"],
    "Power BI": ["power bi", "powerbi", "পাওয়ার বিআই"],
    "Excel": ["excel", "এক্সেল"],
    "Machine learning": ["machine learning", "ml", "মেশিন লার্নিং"],
    "pandas": ["pandas", "পান্ডাস"],
    "Docker": ["docker", "ডকার"],
    "Git": ["git", "github", "গিট"],
    "React": ["react", "react.js"],
    "APIs": ["api", "apis", "fastapi", "rest api"],
    "Tableau": ["tableau"],
    "Statistics": ["statistics", "পরিসংখ্যান"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "NLP": ["nlp", "natural language processing"],
    "AWS": ["aws", "amazon web services"],
}


def mentions(text):
    found = {}
    for line in re.split(r"[\n।;]+", text):
        for skill, aliases in SKILLS.items():
            for alias in aliases:
                match = re.search(r"(?<!\w)" + re.escape(alias) + r"(?!\w)", line, re.I)
                if not match:
                    continue
                if re.search(
                    r"(?:no(?: experience (?:with|in))?|without|never used|learning)\s*$",
                    line[: match.start()],
                    re.I,
                ):
                    continue
                found.setdefault(skill, line.strip()[:280])
    return found


def analyze(data):
    job, cv = data["job"], data["resume"]
    if not all(isinstance(v, str) and 1 <= len(v.strip()) <= 30000 for v in [job, cv]):
        raise ValueError("Provide a job and résumé of up to 30,000 characters each")
    required, evidence = mentions(job), mentions(cv)
    if not required:
        raise ValueError(
            "No supported job skills detected. Try Python, SQL or Power BI."
        )
    matrix = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)).fit_transform(
        [job, cv]
    )
    similarity = float((matrix[0] @ matrix[1].T).toarray()[0, 0])
    missing = [k for k in required if k not in evidence]
    rows = []
    for k in sorted(required, key=lambda k: k in evidence):
        if k in evidence:
            rows.append(
                [k, "Mentioned", evidence[k], f"How did you verify your {k} work?"]
            )
        else:
            week = missing.index(k) + 1
            rows.append(
                [
                    k,
                    "Unverified",
                    required[k],
                    f"Week {week} · Build a {k} example on a small dataset. Publish one test and explain a limitation.",
                ]
            )
    return {
        "metrics": {
            "Skill coverage": f"{1-len(missing)/len(required):.0%}",
            "Text similarity": f"{similarity:.1%}",
            "Gaps": len(missing),
        },
        "columns": ["Skill", "Status", "Source line", "Practice or interview prompt"],
        "rows": rows,
        "note": "Mentions are not proof of proficiency. Review negations and optional requirements manually. For self-study only.",
    }
