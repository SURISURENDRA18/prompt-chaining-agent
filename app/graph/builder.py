from langgraph.graph import StateGraph, END

from app.graph.state import AgentState
from app.nodes.planner import planner_node
from app.nodes.executor import executor_node
from app.nodes.validator import validator_node
from app.nodes.synthesizer import synthesizer_node


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_node)
    graph.add_node("executor", executor_node)
    graph.add_node("validator", validator_node)
    graph.add_node("synthesizer", synthesizer_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "executor")
    graph.add_edge("executor", "validator")

    def route(state):
        if state["current_step"] < len(state["steps"]):
            return "executor"
        return "synthesizer"

    graph.add_conditional_edges("validator", route)

    graph.add_edge("synthesizer", END)

    return graph.compile()