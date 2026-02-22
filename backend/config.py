SUPPORTED_FEATURES = {
    "resume": {
        "description": "Upload your resume for analysis",
        "response": " Analyzing your resume... (Feature coming soon!)",
        "prompt": "You are a resume expert analyzing key improvements..."
    },
    "roadmap": {
        "description": "Get a detailed career roadmap",
        "response": "Building your career roadmap...",
        "prompt": "You are a career advisor creating step-by-step plans..."
    },
    "job_trends": {
        "description": "View job market trends",
        "response": " Fetching latest job trends...",
        "prompt": "You analyze job market data to identify trends..."
    },
    "company_insights": {
        "description": "Explore insights about companies",
        "response": "Gathering company insights...",
        "prompt": "You provide detailed analyses of tech companies..."
    }
}

WELCOME_MESSAGE = """ Hello! I can help with:
- Resume analysis: Upload your resume for analysis
- Career roadmap: Get a detailed career roadmap
- Job trends: View job market trends
- Company insights: Explore insights about companies"""

INTENT_PROMPT = """
You are an intent classification expert for a career chatbot. Your job is to classify the user's message into one of the following intents:

- greeting: For messages like "hi", "hello", or "hey".
- resume: When the user wants resume review, analysis, or improvement.
- roadmap: When the user asks about a career path or steps to reach a goal.
- job_trends: When the user wants to know popular jobs or trending careers.
- company_insights: When the user asks about a company, its interview process, or skills required.
- general_chat: When the user is asking general questions not related to any feature.
- unknown: When it doesn't match anything.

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

Respond with exactly one line: "Intent: <intent_name>".

Now classify the following user message:
User: "{input}"
Intent:
"""




