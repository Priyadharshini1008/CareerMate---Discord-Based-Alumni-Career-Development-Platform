from backend.llama3_wrapper import get_gemma_response

def job_trends(user_input: str) -> str:
    prompt = f"""
You are a career assistant. Given a domain or field, list the most trending jobs in that domain based on your knowledge.

Respond in this markdown format:
**Job Title**
- Key Skills (use 2-3 bullet points)
- Brief Description (1–2 lines)

Keep the response concise, well-structured, and **under 1500 characters** (Discord has limits).
Respond in clean Markdown format.

### Example:
Trending jobs in Cybersecurity:
**1. Security Analyst**
- Network security, incident response
- Monitors systems for threats and responds to breaches

**2. Penetration Tester**
- Ethical hacking, vulnerability scanning
- Tests systems to find exploitable security gaps

---

Now generate trending jobs in {user_input}:

Begin your response with: **Trending Jobs in {user_input.capitalize()}**
""".strip()

    full_response = get_gemma_response(prompt, max_tokens=500)
    cleaned = full_response.replace(prompt, '').strip()

    # Optional cleanup
    cleaned = cleaned.replace("•", "-")
    return cleaned[:2000]
