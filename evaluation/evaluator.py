from services.cortex_service import complete

def evaluate_result(question: str, sql: str, result: dict) -> dict:

    prompt = f"""
You are an AI evaluator.

Evaluate if the SQL and result correctly answer the question.

Return JSON ONLY:

{{
"score": 0-100,
"confidence": "low/medium/high",
"reason": "short explanation"
}}

Question:
{question}

SQL:
{sql}

Result:
{result}
"""

    raw = complete(prompt)

    try:
        import json
        return json.loads(raw)
    except:
        return {
            "score": 50,
            "confidence": "low",
            "reason": "Evaluation failed"
        }