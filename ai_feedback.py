from google import genai


def get_feedback(resume, job):
    client = genai.Client()  # reads GEMINI_API_KEY
    prompt = (
        "Compare this resume with the job description. "
        "Give 3 short, specific improvements. Do not invent experience. "
        "Reply in plain text.\n\n"
        f"RESUME:\n{resume}\n\nJOB:\n{job}"
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash", contents=prompt
    )
    return response.text