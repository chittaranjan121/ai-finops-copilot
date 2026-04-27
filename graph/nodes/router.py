def router_node(state):
    print("\n🧠 Routing...")

    q = state["question"].lower()

    if any(word in q for word in ["previous", "history", "last question"]):
        state["tool"] = "memory"
    else:
        state["tool"] = "sql"

    print("Selected tool:", state["tool"])

    return state