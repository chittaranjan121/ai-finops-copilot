from db.connection import get_connection
from app.config import MODEL_NAME

def complete(prompt: str) -> str:
    conn = get_connection()
    cursor = conn.cursor()

    query = f"""
    SELECT SNOWFLAKE.CORTEX.COMPLETE(
        '{MODEL_NAME}',
        $$ {prompt} $$
    );
    """

    cursor.execute(query)

    row = cursor.fetchone()   # ✅ fetch ONCE

    print("Cortex Raw Output:", row)  # debug

    if not row or not row[0]:
        print("❌ Empty response from Cortex")
        return ""

    result = row[0]

    cursor.close()
    conn.close()

    return result.strip()