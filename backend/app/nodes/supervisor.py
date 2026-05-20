"""
Supervisor node for the medical diagnostic multi-agent system.
Orchestrates the workflow and decides the next step.
"""
from typing import Literal
from app.state import MedicalState


def supervisor_node(state: MedicalState) -> MedicalState:
    """
    Supervisor node that orchestrates the workflow.
    Decides which agent to call next based on the current state.
    """
    messages = state.get("messages", [])
    question_count = state.get("question_count", 0)
    diagnostic_summary = state.get("diagnostic_summary")
    physician_treatment = state.get("physician_treatment")
    
    # Determine next step based on current state
    if not diagnostic_summary:
        # No diagnostic summary yet, go to diagnostic agent
        next_step: Literal["diagnostic_agent", "physician_review", "report_agent", "FINISH"] = "diagnostic_agent"
    elif not physician_treatment:
        # Diagnostic done, need physician review
        next_step = "physician_review"
    else:
        # Physician review done, generate final report
        next_step = "report_agent"
    
    return {
        **state,
        "next": next_step
    }
