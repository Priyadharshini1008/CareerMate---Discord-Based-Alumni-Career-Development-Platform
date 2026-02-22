import re
from backend.llama3_wrapper import get_gemma_response  # rename to get_llama_response if needed

def get_company_insights(user_prompt: str) -> str:
    if not user_prompt:
        return "⚠️ Please provide a company name or your query."

    # Extract company name (basic heuristic)
    match = re.search(r"(tcs|infosys|zoho|wipro|hcl|amazon|google|microsoft|accenture|cognizant|ibm|oracle|deloitte)", user_prompt.lower())
    company = match.group(1).capitalize() if match else "the mentioned company"

    # Check what the user wants
    wants = {
        "intro": re.search(r"(about|intro|describe|what is)", user_prompt.lower()),
        "roles": re.search(r"(role|position|job profile)", user_prompt.lower()),
        "skills": re.search(r"(skill|technologies|languages)", user_prompt.lower()),
        "process": re.search(r"(interview|round|process|hiring)", user_prompt.lower()),
        "questions": re.search(r"(question|ask|mcq|coding)", user_prompt.lower()),
        "focus": re.search(r"(focus|emphasize|look for)", user_prompt.lower()),
        "tips": re.search(r"(tips|prepare|how to crack|advice)", user_prompt.lower())
    }

    # Build prompt dynamically
    prompt_parts = [f"You are an expert career assistant. Provide insights about **{company}** based on the following user query:\n"]

    if wants["intro"]: prompt_parts.append("• A short company intro")
    if wants["roles"]: prompt_parts.append("• Common job roles or positions")
    if wants["skills"]: prompt_parts.append("• Key skills or technologies required")
    if wants["process"]: prompt_parts.append("• Interview or hiring process")
    if wants["questions"]: prompt_parts.append("• Typical questions asked")
    if wants["focus"]: prompt_parts.append("• What the company mainly focuses on")
    if wants["tips"]: prompt_parts.append("• Tips to prepare for that company")

    # If nothing matched, return all by default
    if len(prompt_parts) == 1:
        prompt_parts.append("• A full overview: intro, skills, roles, interview process, questions, and tips")

    prompt = "\n".join(prompt_parts) + "\nRespond in bullet points or Markdown."

    return get_gemma_response(prompt, max_tokens=500)  # or get_llama_response if renamed
