from app.core.llm import llm_call

def synthesizer_node(state):
    context = "\n".join(state["results"])

    prompt = f"""
    Using these completed steps:

    {context}

    Give final answer for:

    {state['query']}
    """

    state["final_answer"] = llm_call(prompt)

    return state