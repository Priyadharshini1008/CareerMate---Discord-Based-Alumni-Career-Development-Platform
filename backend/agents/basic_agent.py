from langgraph.graph import Graph
from backend.llama3_wrapper import classify_intent, generate_response  # ⬅️ Updated import
from backend.config import WELCOME_MESSAGE, SUPPORTED_FEATURES

# ✅ Import feature agent functions
from backend.agents.resume_agent import analyze_resume
from backend.agents.career_roadmap import get_roadmap_response
from backend.agents.job_trends import job_trends
from backend.agents.company_agent import get_company_insights

def classify(state: dict) -> dict:
    user_input = state["user_input"]
    file_path = state.get("file_path")  # ✅ grab the file_path from state
    intent = classify_intent(user_input)
    return {"intent": intent, "user_input": user_input, "file_path": file_path}  # ✅ include it in output

def respond(state: dict) -> dict:
    user_input = state["user_input"]
    intent = state["intent"]

    if intent == "greeting":
        return {"response": WELCOME_MESSAGE}
    elif intent == "general_chat":
        return {"response": generate_response(user_input)}
    elif intent == "resume":
        return {"response": analyze_resume(user_input, state.get("file_path"))}
    elif intent == "roadmap":
        return {"response": get_roadmap_response(user_input)}
    elif intent == "job_trends":
        return {"response": job_trends(user_input)}
    elif intent == "company_insights":
        return {"response": get_company_insights(user_input)}
    else:
        return {"response": "❌ Sorry, I can't help with that.Its out of my scope.Type 'hi' to see options."}

def build_graph():
    graph = Graph()
    graph.add_node("classify", classify)
    graph.add_node("respond", respond)
    graph.set_entry_point("classify")
    graph.add_edge("classify", "respond")
    graph.set_finish_point("respond")
    return graph
