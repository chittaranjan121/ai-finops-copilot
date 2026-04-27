from evaluation.evaluator import evaluate_result

def evaluate_node(state):
    print("\n📊 Evaluating result...")

    if state.get("error"):
        state["evaluation"] = {
            "score": 0,
            "confidence": "low",
            "reason": "Execution failed"
        }
        return state

    evaluation = evaluate_result(
        state["question"],
        state["sql"],
        state["result"]
    )

    state["evaluation"] = evaluation

    print("Evaluation:", evaluation)

    return state