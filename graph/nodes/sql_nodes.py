from services.sql_service import generate_sql
from db.connection import get_connection
from guardrails.sql_guard import is_safe_sql
from services.cortex_service import complete

# -----------------------------------
# GENERATE NODE
# -----------------------------------
def generate_node(state):
    print("\n🧾 Generating SQL...")

    sql, error_type = generate_sql(state["question"])

    # 🔥 HANDLE ERRORS
    if error_type == "unsafe_intent":
        print("🚫 Unsafe intent detected")

        state["error"] = "unsafe_intent"
        state["result"] = {
            "message": "Destructive operations are not allowed."
        }
        return state

    if error_type == "invalid_schema":
        state["error"] = "invalid_schema"
        state["result"] = {
            "message": "Invalid database/schema referenced."
        }
        return state

    if error_type == "invalid_sql":
        state["error"] = "invalid_sql"
        state["result"] = {
            "message": "Could not generate valid SQL."
        }
        return state

    state["sql"] = sql
    print("SQL:", sql)

    return state


# -----------------------------------
# EXECUTE NODE
# -----------------------------------
def execute_node(state):
    print("\n🚀 Executing SQL...")

    if not is_safe_sql(state["sql"]):
        print("🚫 Blocked unsafe SQL")

        state["error"] = "unsafe_sql"
        return state

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(state["sql"])

        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        print("Rows:", rows)

        state["result"] = {
            "columns": columns,
            "rows": rows
        }

        state["error"] = ""

        cursor.close()
        conn.close()

    except Exception as e:
        print("❌ ERROR:", e)
        state["error"] = str(e)

    return state


# -----------------------------------
# FIX NODE
# -----------------------------------
def fix_node(state):
    print(f"\n🔧 Fixing SQL... (Retry #{state['retry_count'] + 1})")

    prompt = f"""
Fix the SQL query.

Rules:
- Return ONLY SQL
- Must be SELECT only
- No explanation

Question:
{state['question']}

Broken SQL:
{state['sql']}

Error:
{state['error']}
"""

    fixed_sql = complete(prompt)
    fixed_sql = fixed_sql.replace("```sql", "").replace("```", "").strip()

    state["retry_count"] += 1

    if not fixed_sql or "select" not in fixed_sql.lower():
        print("❌ Invalid fix")
        state["error"] = "invalid_fix"
        return state

    state["sql"] = fixed_sql
    print("Fixed SQL:", fixed_sql)

    return state


# -----------------------------------
# ERROR ROUTING
# -----------------------------------
def check_error(state):
    print("🔍 Retry Count:", state["retry_count"])

    if state["error"] in ["unsafe_intent", "invalid_schema"]:
        return "fail"

    if state["error"] == "invalid_fix":
        if state["retry_count"] >= 2:
            return "fail"
        return "fix"

    if state["error"]:
        if state["retry_count"] < 2:
            return "fix"
        return "fail"

    return "success"