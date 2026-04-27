from fastapi import FastAPI
from graph.builder import build_graph

app = FastAPI()
graph = build_graph()

@app.post("/query")
def run_query(request: dict):

    state = {
        "question": request["question"],
        "sql": "",
        "result": {},
        "error": "",
        "retry_count": 0,
        "tool": ""
    }

    result = graph.invoke(state)

    return {
        "sql": result.get("sql"),
        "result": result.get("result"),
        "explanation": result.get("explanation"),
        "evaluation": result.get("evaluation")
    }