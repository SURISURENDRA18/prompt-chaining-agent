from app.core.llm import llm_call
from app.tools import web_search

def executor_node(state):
    step = state["steps"][state["current_step"]]

    if any(word in step.lower() for word in [
        "latest", "news", "today", "search", "find",
        "market", "price", "research"
    ]):
        search_result = web_search(step)

        prompt = f"""
        Use this web data:

        {search_result}

        Complete this task:

        {step}
        """
    else:
        prompt = f"""
        Complete this task:

        {step}
        """

    result = llm_call(prompt)

    state["results"].append(result)
    state["current_step"] += 1

    return state