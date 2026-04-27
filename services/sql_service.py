from services.cortex_service import complete
from memory.store import get_history
import re

# -----------------------------------
# AVAILABLE DATASETS
# -----------------------------------
AVAILABLE_DATASETS = """
- SNOWFLAKE.ACCOUNT_USAGE → usage, query history
- SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
- GENAI_DB.PUBLIC → application data
- DEMO_DB.PUBLIC → demo/test data
"""

VALID_PREFIXES = [
    "SNOWFLAKE.ACCOUNT_USAGE",
    "GENAI_DB.PUBLIC",
    "DEMO_DB.PUBLIC"
]

# -----------------------------------
# EXTRACT CLEAN SQL
# -----------------------------------
def extract_sql(text: str) -> str:
    if not text:
        return ""

    text = text.strip()

    # If already clean SQL
    if text.lower().startswith("select"):
        return text

    match = re.search(r"select[\s\S]+?;", text, re.IGNORECASE)
    if match:
        return match.group(0).strip()

    return ""


# -----------------------------------
# VALIDATE DATASET
# -----------------------------------
def is_valid_dataset(sql: str) -> bool:
    sql_lower = sql.lower()
    return any(prefix.lower() in sql_lower for prefix in VALID_PREFIXES)


# -----------------------------------
# MAIN FUNCTION
# -----------------------------------
def generate_sql(question: str) -> tuple[str, str]:

    

    history = get_history()

    prompt = f"""
You are a Snowflake SQL expert.

You are part of a conversational AI system.

Conversation History:
{history}

Use the history to understand context for follow-up questions.

---

TASK:
Generate SQL for the current question.

STRICT RULES:
- ONLY generate SELECT queries
- NEVER use DROP, DELETE, TRUNCATE, ALTER, INSERT, UPDATE
- ALWAYS use fully qualified names:
    database.schema.table
- Use ONLY the datasets listed below
- Do NOT hallucinate databases or schemas
- Output MUST start with SELECT
- Return ONLY SQL (no explanation, no comments)

---

EXAMPLE:

Question: warehouse billing
Correct SQL:
SELECT 
    WAREHOUSE_NAME,
    SUM(CREDITS_USED) AS TOTAL_CREDITS
FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
GROUP BY WAREHOUSE_NAME;

---

Available datasets:
{AVAILABLE_DATASETS}

---

Current Question:
{question}
"""

    raw = complete(prompt)
    raw_text = raw if isinstance(raw, str) else str(raw)

    print("🧠 Raw LLM Output:\n", raw_text)

    # -----------------------------------
    # DETECT UNSAFE INTENT (LLM refusal)
    # -----------------------------------
    if any(x in raw_text.lower() for x in ["cannot assist", "not allowed", "prohibit"]):
        return "", "unsafe_intent"

    # -----------------------------------
    # EXTRACT SQL
    # -----------------------------------
    sql = extract_sql(raw_text)

    if not sql:
        print("❌ SQL extraction failed")
        return "", "invalid_sql"

    # -----------------------------------
    # VALIDATE SELECT
    # -----------------------------------
    if "select" not in sql.lower():
        return "", "invalid_sql"

    # -----------------------------------
    # VALIDATE DATASET
    # -----------------------------------
    if not is_valid_dataset(sql):
        return "", "invalid_schema"

    return sql, ""