from services.explain_service import generate_explanation

def explain_node(state):
    print("\n💡 Generating explanation...")

    # If error → skip explanation
    if state.get("error"):
        state["explanation"] = "No explanation due to error."
        return state

    explanation = generate_explanation(
        state["question"],
        state["sql"],
        state["result"]
    )

    state["explanation"] = explanation

    print("Explanation:", explanation)

    return state