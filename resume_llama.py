import subprocess

# ✔️ This function sends the extracted resume text to LLaMA
def analyze_resume_with_llama(resume_text: str) -> str:
    prompt = f"""
You are a resume analysis expert. Read the following resume text and identify the most suitable job role for the candidate.

Resume:
\"\"\"{resume_text}\"\"\"

Respond with ONLY the job role. Example:
- "Software Developer"
- "Data Analyst"
- "Machine Learning Engineer"
- "UI/UX Designer"
- "Network Engineer"

Job Role:
"""

    try:
        result = subprocess.run(
            ["ollama", "run", "llama3"],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=180
        )

        if result.returncode != 0:
            return f"Ollama Error: {result.stderr.decode().strip()}"
        
        return result.stdout.decode().strip()

    except Exception as e:
        return f"Model Error: {str(e)}"
