"""
Main LangGraph configuration for the medical diagnostic multi-agent system.
"""
from typing import Annotated, Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages

from app.state import MedicalState
from app.nodes.supervisor import supervisor_node
from app.nodes.diagnostic_agent import diagnostic_agent_node
from app.nodes.physician_review import physician_review_node
from app.nodes.report_agent import report_agent_node


def route_supervisor(state: MedicalState) -> Literal["diagnostic_agent", "physician_review", "report_agent", "FINISH"]:
    """
    Route function for the supervisor to decide the next node.
    """
    next_step = state.get("next", "diagnostic_agent")
    return next_step


# Build the graph
workflow = StateGraph(MedicalState)

# Add nodes
workflow.add_node("supervisor", supervisor_node)
workflow.add_node("diagnostic_agent", diagnostic_agent_node)
workflow.add_node("physician_review", physician_review_node)
workflow.add_node("report_agent", report_agent_node)

# Set entry point
workflow.set_entry_point("supervisor")

# Add edges
workflow.add_conditional_edges(
    "supervisor",
    route_supervisor,
    {
        "diagnostic_agent": "diagnostic_agent",
        "physician_review": "physician_review",
        "report_agent": "report_agent",
        "FINISH": END
    }
)

# After diagnostic agent, go back to supervisor
workflow.add_edge("diagnostic_agent", "supervisor")

# After physician review, go back to supervisor
workflow.add_edge("physician_review", "supervisor")

# After report agent, go back to supervisor (which will route to FINISH)
workflow.add_edge("report_agent", "supervisor")

# Compile the graph
graph = workflow.compile()

# For LangGraph Studio compatibility
if __name__ == "__main__":
    print("Medical Diagnostic Graph compiled successfully")
    print("Graph is ready for LangGraph Studio")
