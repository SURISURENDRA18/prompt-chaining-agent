from app.core.llm import llm_call

def planner_node(state):
    prompt = f"""
    Break this query into step-by-step tasks:

    {state['query']}

    Return one step per line.
    """

    response = llm_call(prompt)

    state["steps"] = [x for x in response.split("\n") if x.strip()]
    state["results"] = []
    state["current_step"] = 0

    return state