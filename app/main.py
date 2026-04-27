import os 
from graph.builder import build_graph
from memory.store import init_db
init_db()


graph=build_graph()

if __name__=="__main__":
    print("AI FinOps Copilot (type 'exit' to quit)\n")
    while True:
        question=input("Ask Question:")
        if question.lower()=="exit":
            break
        state={
            "question": question,
            "sql": "",
            "result": {},
            "error": "",
            "retry_count": 0,
            "tool": ""
        }
        result = graph.invoke(state)
        print(graph.get_graph().draw_ascii())
        print("\n📊 Result:")
        print(result["result"])
        print("\n------------------\n")