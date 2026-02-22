from backend.llama3_wrapper import get_gemma_response

def get_roadmap_response(user_input: str) -> str:
    prompt = f"""
You are a professional career mentor AI.

Your job is to generate a step-by-step roadmap for someone who wants to become a **{user_input}**.

Include:
1. Stage-wise career path (e.g., Beginner → Intermediate → Advanced)
2. Key skills to learn at each stage
3. Recommended certifications or resources
4. Final goal or job role target
5. Additional advice (like networking or internships)

Respond in clean Markdown format with clear sections.

### Example:

Goal: Data Scientist

**Career Roadmap:**

**1. Beginner Stage**
- Learn Python, statistics, and basic data visualization
- Resource: "Python for Data Science" by IBM on Coursera

**2. Intermediate Stage**
- Learn SQL, machine learning basics, and real projects
- Certification: Google Data Analytics Certificate

**3. Advanced Stage**
- Work with deep learning, big data, and cloud platforms
- Certification: TensorFlow Developer Certificate

**Target Role:** Junior → Associate → Senior Data Scientist

**Tips:**
- Build projects on Kaggle
- Contribute to open source
- Network via LinkedIn and AI meetups

---

Now create a roadmap for: **{user_input}**
""".strip()

    response = get_gemma_response(prompt, max_tokens=550)
    return response.strip()[:2000]
