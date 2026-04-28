import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
import pandas as pd
from graph.builder import build_graph
from memory.store import init_db, save_interaction

# -----------------------------------
# INIT
# -----------------------------------
init_db()
graph = build_graph()

st.set_page_config(page_title="AI FinOps Copilot", layout="wide")

st.title("🤖 AI FinOps Copilot")

# -----------------------------------
# SESSION MEMORY (UI only)
# -----------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------------
# INPUT
# -----------------------------------
question = st.text_input("Ask your question")

if st.button("Run"):

    if question:
        with st.spinner("Thinking..."):

            state = {
                "question": question,
                "sql": "",
                "result": {},
                "error": "",
                "retry_count": 0,
                "tool": ""
            }

            result = graph.invoke(state)

            # -----------------------------------
            # SAVE MEMORY
            # -----------------------------------
            answer_str = str(result.get("result", {}))
            save_interaction(question, answer_str)

            # -----------------------------------
            # SQL
            # -----------------------------------
            if result.get("sql"):
                st.subheader("🧾 Generated SQL")
                st.code(result["sql"], language="sql")

            # -----------------------------------
            # RESULT TABLE
            # -----------------------------------
            res = result.get("result", {})

            st.subheader("📊 Results")

            if "columns" in res and res["columns"]:
                df = pd.DataFrame(res["rows"], columns=res["columns"])
                st.dataframe(df)

            elif "message" in res:
                st.warning(res["message"])

            else:
                st.write(res)

            # -----------------------------------
            # EXPLANATION
            # -----------------------------------
            if result.get("explanation"):
                st.subheader("💡 Explanation")
                st.success(result["explanation"])

            # -----------------------------------
            # EVALUATION
            # -----------------------------------
            if result.get("evaluation"):
                eval_data = result["evaluation"]

                st.subheader("📈 Evaluation")

                col1, col2 = st.columns(2)
                col1.metric("Score", eval_data.get("score", 0))
                col2.metric("Confidence", eval_data.get("confidence", ""))

                st.write("Reason:", eval_data.get("reason", ""))

            # -----------------------------------
            # DEBUG (optional)
            # -----------------------------------
            with st.expander("🔍 Debug Info"):
                st.json(result)