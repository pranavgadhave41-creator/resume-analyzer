from flask import Flask, render_template, request
from pypdf import PdfReader

from resume_analyzer import analyze

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    score = error = None
    matched = missing = []
    if request.method == "POST":
        try:
            pages = PdfReader(request.files["resume"].stream).pages
            resume = "\n".join(page.extract_text() or "" for page in pages)
        except Exception:
            resume = ""
        if not resume.strip():
            error = "Could not read this file. Upload a PDF with selectable text."
        else:
            score, matched, missing = analyze(resume, request.form["job"])
            if score is None:
                error = "No known skills found. Paste the full job description."
    return render_template(
        "index.html", score=score, matched=matched, missing=missing, error=error
    )


if __name__ == "__main__":
    app.run(debug=True)