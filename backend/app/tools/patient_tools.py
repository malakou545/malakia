from typing import Dict, Any
from langchain_core.tools import tool


@tool
def ask_patient(question: str) -> Dict[str, Any]:
    """
    Ask a question to the patient and record their answer.
    This tool is used by the Diagnostic Agent to gather information.
    
    Args:
        question: The question to ask the patient
        
    Returns:
        Dictionary containing the question and a placeholder for the answer
    """
    return {
        "question": question,
        "answer_required": True,
        "status": "waiting_for_patient"
    }


@tool
def record_patient_answer(answer: str) -> Dict[str, Any]:
    """
    Record the patient's answer to a question.
    
    Args:
        answer: The patient's answer
        
    Returns:
        Confirmation that the answer was recorded
    """
    return {
        "answer": answer,
        "status": "recorded"
    }


@tool
def get_question_count() -> Dict[str, int]:
    """
    Get the current number of questions asked.
    
    Returns:
        Dictionary with the question count
    """
    return {
        "question_count": 0  # This will be managed by the state
    }
