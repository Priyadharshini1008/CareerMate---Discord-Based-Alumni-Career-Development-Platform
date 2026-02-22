import subprocess
import json
from backend.config import INTENT_PROMPT

# ✅ Ollama call using subprocess for local llama3 model
def get_gemma_response(prompt: str, max_tokens=300) -> str:
    try:
        command = [
            "ollama", "run", "llama3",
            "--format", "json"  # Ensures clean format if needed
        ]
        
        # Use echo to send prompt into the model
        result = subprocess.run(
            ["ollama", "run", "llama3"],
            input=prompt.encode('utf-8'),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=180
        )

        if result.returncode != 0:
            return f"⚠️ Ollama Error: {result.stderr.decode('utf-8').strip()}"

        output_text = result.stdout.decode('utf-8').strip()

        # Optional: clean response if it echoes prompt
        if prompt in output_text:
            return output_text.split(prompt)[-1].strip()
        return output_text.strip()

    except subprocess.TimeoutExpired:
        return " Ollama request timed out."
    except Exception as e:
        return f"Ollama Error: {str(e)}"


# ✅ Static + LLM intent classification (unchanged)
def classify_intent(user_input: str) -> str:
    user_input_lower = user_input.lower()
    promptt = f"""
 You are an intent classification expert for a career chatbot. Your job is to classify the user's message into one of the following intents:

- greeting: For messages like "hi", "hello", or "hey".
- resume: When the user wants resume review, analysis, or improvement.
- roadmap: When the user asks about a career path or steps to reach a goal.
- job_trends: When the user wants to know popular jobs or trending careers.
- company_insights: When the user asks about a company, its interview process, or skills required.
- general_chat → for questions related to education, careers, learning, or technology.
- unknown → for questions unrelated to careers, like sports, music, movies, politics, or general entertainment.

Examples:
User: "hi there"
Intent: greeting

User: "show me trending jobs in 2024"
Intent: job_trends

User: "can you tell me the interview process at Zoho?"
Intent: company_insights

User: "I want to become a data scientist"
Intent: roadmap

User: "analyze my resume"
Intent: resume

User: "tell me what is generative AI?"
Intent: general_chat

user: "famous football player in the world"
Intent: unknown

Respond with only the intent label — nothing else.

User: {user_input}
Intent:"""

    keyword_map = {
        "greeting": ["hi", "hello", "hey", "hii"],
        "resume": ["resume", "cv", "review my resume", "upload resume"],
        "roadmap": ["career roadmap", "roadmap", "path to become", "guide me", "career path"],
        "job_trends": ["job trends", "hiring trends", "job market", "demand for jobs", "trending jobs"],
        "company_insights": ["company insights", "about company", "interview process", "company details", "how is it at", "info about"]
    }

    for intent, keywords in keyword_map.items():
        if any(keyword in user_input_lower for keyword in keywords):
            print(f" Matched via keywords: {intent}")
            return intent

    # Fallback to LLM classification
    prompt = promptt.format(input=user_input)
    output = get_gemma_response(prompt, max_tokens=20)

    output_clean = output.strip().lower()
    output_clean = output_clean.replace("intent:", "").replace("-", "").strip().rstrip(".")
    valid_intents = ["greeting", "resume", "roadmap", "job_trends", "company_insights", "general_chat","unknown"]

    if output_clean in valid_intents:
        return output_clean

    print(" No recognizable intent found. Defaulting to 'general_chat'")
    return "unknown"


# ✅ General prompt response
def generate_response(prompt: str) -> str:
    return get_gemma_response(prompt, max_tokens=100)  # reduce from 180
