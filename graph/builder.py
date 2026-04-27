from langgraph.graph import StateGraph
from graph.state import AgentState
from graph.nodes.router import router_node
from graph.nodes.sql_nodes import generate_node, execute_node, fix_node, check_error
from graph.nodes.eval_node import evaluate_node
from graph.nodes.explain_node import explain_node   

def build_graph():
    builder = StateGraph(AgentState)

    # Nodes
    builder.add_node("router", router_node)
    builder.add_node("generate", generate_node)
    builder.add_node("execute", execute_node)
    builder.add_node("fix", fix_node)
    builder.add_node("explain", explain_node)       
    builder.add_node("evaluate", evaluate_node)

    # Entry
    builder.set_entry_point("router")

    # For now: always go SQL
    builder.add_edge("router", "generate")

    # Generate → Execute or Evaluate (if error)
    builder.add_conditional_edges(
        "generate",
        lambda s: "error" if s.get("error") else "ok",
        {
            "error": "evaluate",
            "ok": "execute"
        }
    )

    # Execute → Fix / Explain / Evaluate
    builder.add_conditional_edges(
        "execute",
        check_error,
        {
            "fix": "fix",
            "success": "explain",   
            "fail": "evaluate"
        }
    )

    # Fix loop
    builder.add_edge("fix", "execute")

    # 🔥 NEW FLOW
    builder.add_edge("explain", "evaluate")

    # End
    builder.add_edge("evaluate", "__end__")

    return builder.compile()