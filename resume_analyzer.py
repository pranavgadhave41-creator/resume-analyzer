"""Resume Analyzer: compare your resume with a job description.

Run:  python resume_analyzer.py resume.pdf job.txt
Demo: python resume_analyzer.py
"""
import re
import sys
from pathlib import Path

# Skill name -> ways it can be written. Add more as you need them.
SKILLS = {
    "Python": ["python"],
    "Java": ["java"],
    "C++": ["c++"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "React": ["react", "reactjs"],
    "Node.js": ["node.js", "nodejs", "node js"],
    "Flask": ["flask"],
    "Django": ["django"],
    "SQL": ["sql", "mysql", "postgresql"],
    "MongoDB": ["mongodb"],
    "Git": ["git", "github"],
    "REST API": ["rest api", "rest apis", "restful"],
    "Docker": ["docker"],
    "AWS": ["aws"],
    "Machine Learning": ["machine learning", "ml"],
    "Data Structures": ["data structures", "dsa"],
}


def read_text(filename):
    path = Path(filename)
    if not path.is_file():
        sys.exit(f"File not found: {path}")
    if path.suffix.lower() != ".pdf":
        return path.read_text(encoding="utf-8", errors="ignore")
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("To read PDF files, run: pip install pypdf")
    text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    if not text.strip():
        sys.exit("No text found in this PDF (it may be a scanned image).")
    return text


def find_skills(text):
    text = " ".join(text.lower().split())
    return {
        skill
        for skill, names in SKILLS.items()
        if any(
            re.search(rf"(?<![a-z0-9.]){re.escape(name)}(?![a-z0-9+#])", text)
            for name in names
        )
    }


def analyze(resume, job):
    have, need = find_skills(resume), find_skills(job)
    matched, missing = sorted(have & need), sorted(need - have)
    score = round(100 * len(matched) / len(need)) if need else None
    return score, matched, missing


def main():
    if len(sys.argv) == 3:
        resume, job = read_text(sys.argv[1]), read_text(sys.argv[2])
    elif len(sys.argv) == 1:
        print("Demo with sample text")
        resume = "Skills: HTML, CSS, JavaScript, React, Node.js, Python"
        job = "Intern needed: Python, React, SQL, Git and REST APIs."
    else:
        sys.exit("Usage: python resume_analyzer.py resume.pdf job.txt")

    score, matched, missing = analyze(resume, job)
    if score is None:
        sys.exit("No known skills found in the job description.")
    print(f"\nMatch score: {score}%")
    print("Matched:", ", ".join(matched) or "none")
    print("Missing:", ", ".join(missing) or "none")


if __name__ == "__main__":
    main()