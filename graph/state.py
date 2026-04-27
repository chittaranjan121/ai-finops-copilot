from typing import TypedDict


class AgentState(TypedDict):
    question: str
    sql: str
    result: dict
    error: str
    retry_count: int
    tool: str
    evaluation: dict
    explanation: str