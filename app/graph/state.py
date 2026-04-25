from typing import TypedDict, List

class AgentState(TypedDict):
    query: str
    steps: List[str]
    results: List[str]
    current_step: int
    final_answer: str