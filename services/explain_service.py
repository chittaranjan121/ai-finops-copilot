from services.cortex_service import complete

def generate_explanation(question: str, sql: str, result: dict) -> str:

    prompt = f"""
You are a data analyst.

Explain the query result in simple business terms.

Rules:
- Be concise
- Highlight key insights
- Mention top values if relevant
- Do NOT repeat raw table
- Do NOT include SQL

Question:
{question}

SQL:
{sql}

Result:
{result}
"""

    explanation = complete(prompt)

    return explanation.strip()