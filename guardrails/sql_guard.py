def is_safe_sql(sql: str) -> bool:
    sql_lower = sql.lower()

    dangerous = ["drop", "delete", "truncate", "alter"]

    return not any(word in sql_lower for word in dangerous)