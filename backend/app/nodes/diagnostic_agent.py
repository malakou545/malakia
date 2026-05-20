"""
Diagnostic Agent node for the medical diagnostic multi-agent system.
Asks questions to the patient and generates preliminary clinical synthesis.
"""
from typing import List
from app.state import MedicalState
from app.tools.patient_tools import ask_patient, record_patient_answer
from app.tools.care_tools import recommend_interim_care, check_red_flags


# Predefined questions for patient interaction
PATIENT_QUESTIONS = [
    "Quels sont vos symptômes principaux ?",
    "Depuis combien de temps ressentez-vous ces symptômes ?",
    "Avez-vous de la fièvre ? Si oui, quelle est votre température ?",
    "Avez-vous des antécédents médicaux ou des maladies chroniques ?",
    "Prenez-vous actuellement des médicaments ?"
]


def diagnostic_agent_node(state: MedicalState) -> MedicalState:
    """
    Diagnostic Agent that asks questions to the patient and generates
    a preliminary clinical synthesis.
    """
    question_count = state.get("question_count", 0)
    patient_answers = state.get("patient_answers", [])
    messages = state.get("messages", [])
    
    # Check if we need to ask more questions
    if question_count < 5:
        # Ask the next question
        current_question = PATIENT_QUESTIONS[question_count]
        
        # Use the ask_patient tool
        tool_result = ask_patient(current_question)
        
        return {
            **state,
            "current_question": current_question,
            "question_count": question_count + 1,
            "messages": messages + [
                {"role": "assistant", "content": f"Question {question_count + 1}: {current_question}"}
            ]
        }
    else:
        # All questions asked, generate diagnostic summary and interim care
        patient_case = state.get("patient_case", "")
        
        # Generate diagnostic summary
        diagnostic_summary = f"""
SYNTHÈSE CLINIQUE PRÉLIMINAIRE
{'=' * 50}

Cas patient: {patient_case}

Réponses patient:
"""
        for i, answer in enumerate(patient_answers, 1):
            diagnostic_summary += f"{i}. {answer}\n"
        
        # Check for red flags
        all_answers = " ".join(patient_answers)
        red_flags_result = check_red_flags(all_answers)
        
        if red_flags_result["red_flags_detected"]:
            diagnostic_summary += f"\n⚠️ ALERTES DÉTECTÉES: {', '.join(red_flags_result['flags'])}\n"
        
        # Generate interim care recommendation
        interim_care_result = recommend_interim_care(all_answers)
        interim_care = interim_care_result["recommendation"]
        
        diagnostic_summary += f"\nRECOMMANDATION INTERMÉDIAIRE:\n{interim_care}\n"
        diagnostic_summary += f"\n{interim_care_result['disclaimer']}\n"
        
        return {
            **state,
            "diagnostic_summary": diagnostic_summary,
            "interim_care": interim_care,
            "messages": messages + [
                {"role": "assistant", "content": "Diagnostic préliminaire terminé. En attente de revue médicale."}
            ]
        }
