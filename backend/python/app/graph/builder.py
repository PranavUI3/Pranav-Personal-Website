from langgraph.graph import StateGraph, START, END

from app.graph.state import AgentState
from app.agents.supervisor import supervisor_node


def build_graph():

    # Create graph with our shared state
    builder = StateGraph(AgentState)

    # Register Supervisor as a node
    builder.add_node("supervisor", supervisor_node)

    # Define workflow connections
    builder.add_edge(START, "supervisor")
    builder.add_edge("supervisor", END)

    # Compile graph
    graph = builder.compile()

    return graph


# Create reusable compiled graph
graph = build_graph()