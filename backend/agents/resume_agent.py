import os
import pdfplumber
import re
from backend.llama3_wrapper import get_gemma_response

def is_valid_pdf(file_path: str) -> bool:
    return bool(file_path and file_path.lower().endswith(".pdf") and os.path.exists(file_path))

def extract_text_from_pdf(file_path: str) -> str:
    try:
        with pdfplumber.open(file_path) as pdf:
            text = "\n".join([
                page.extract_text() or "" 
                for page in pdf.pages
            ])
        return text.strip()
    except Exception as e:
        return f"❌ Error extracting PDF text: {str(e)}"

def extract_job_role(user_prompt: str, resume_text: str) -> str:
    if user_prompt and any(word in user_prompt.lower() for word in ["developer", "engineer", "designer", "manager", "analyst", "scientist"]):
        return user_prompt.lower()

    possible_roles = re.findall(
        r"\b(backend developer|frontend developer|data analyst|data scientist|software engineer|ui\/ux designer|machine learning engineer)\b",
        resume_text, flags=re.I
    )
    return possible_roles[0].lower() if possible_roles else "general"

def analyze_resume(user_prompt: str = "", file_path: str = "") -> str:
    if not is_valid_pdf(file_path):
        return "⚠️ Please upload a valid PDF file."

    resume_text = extract_text_from_pdf(file_path)
    if resume_text.startswith("❌ Error"):
        return resume_text

    words = resume_text.split()
    resume_text = " ".join(words[:800])

    role = extract_job_role(user_prompt, resume_text)

    prompt = f"""
You are an AI resume reviewer for a {role} role.

Review the resume below and give:
- Strengths
- Weaknesses
- Improvements
- Missing skills

Resume:
\"\"\"{resume_text}\"\"\"
""".strip()

    return get_gemma_response(prompt, max_tokens=300)
