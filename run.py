import sys
import traceback
from backend.agents.basic_agent import build_graph
import sys
sys.stdout.reconfigure(encoding="utf-8")



def main():
    try:
        user_input = sys.argv[1] if len(sys.argv) > 1 else ""
        file_path = sys.argv[2] if len(sys.argv) > 2 else ""

        if not user_input.strip():
            print("Empty input received.")
            return

        graph = build_graph()
        app = graph.compile()   # REQUIRED

        state = {
            "user_input": user_input,
            "file_path": file_path
        }

        result = app.invoke(state)

        response = result.get("response", "")
        print(response if response else "No response generated.")

    except Exception:
        print("Internal error occurred. Error Code: CM_RUN_001")
        traceback.print_exc(file=sys.stderr)


if __name__ == "__main__":
    main()
