from typing import Annotated, List
from typing_extensions import TypedDict, Literal
from langgraph.graph.message import add_messages


class MedicalState(TypedDict, total=False):
    """Shared state for the medical diagnostic multi-agent system."""
    
    messages: Annotated[List, add_messages]
    next: Literal[
        "diagnostic_agent",
        "physician_review",
        "report_agent",
        "FINISH"
    ]
    
    # Patient interaction
    question_count: int
    patient_answers: List[str]
    current_question: str
    
    # Diagnostic outputs
    diagnostic_summary: str
    interim_care: str
    
    # Physician review
    physician_treatment: str
    
    # Final report
    final_report: str
    
    # Metadata
    patient_case: str
    thread_id: str
