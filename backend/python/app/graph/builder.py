from langgraph.graph import StateGraph, START, END

from app.graph.state import AgentState

from app.agents.supervisor import supervisor_node
from app.agents.profile_agent import profile_agent_node
from app.agents.projects_agent import projects_agent_node
from app.agents.learning_agent import learning_agent_node
from app.agents.career_agent import career_agent_node
from app.graph.aggregator import (
    aggregator_node,
    stream_aggregator_node,
)

from app.graph.router import route_to_agents


def fallback_node(state: AgentState) -> dict:
    return {
        "final_answer": (
            "I'm sorry, I couldn't identify the right area "
            "to answer your question. Could you rephrase it?"
        )
    }


def build_graph(streaming: bool = False):
    builder = StateGraph(AgentState)

    # Register all agent nodes
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("profile_agent", profile_agent_node)
    builder.add_node("projects_agent", projects_agent_node)
    builder.add_node("learning_agent", learning_agent_node)
    builder.add_node("career_agent", career_agent_node)
    builder.add_node("fallback", fallback_node)

    aggregator = stream_aggregator_node if streaming else aggregator_node
    builder.add_node("aggregator", aggregator, defer=True)

    # Start with Supervisor
    builder.add_edge(START, "supervisor")

    # Dynamically dispatch selected agents
    builder.add_conditional_edges(
        "supervisor",
        route_to_agents,
    )

    # All specialist agents connect to the Aggregator
    builder.add_edge("profile_agent", "aggregator")
    builder.add_edge("projects_agent", "aggregator")
    builder.add_edge("learning_agent", "aggregator")
    builder.add_edge("career_agent", "aggregator")

    # Fallback finishes independently
    builder.add_edge("fallback", END)

    # Aggregator finishes the workflow
    builder.add_edge("aggregator", END)

    return builder.compile()


graph = build_graph()
streaming_graph = build_graph(streaming=True)