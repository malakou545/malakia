"""
Physician Review node for the medical diagnostic multi-agent system.
Human-in-the-Loop step where the treating physician reviews and provides treatment.
"""
from typing import Literal
from app.state import MedicalState


def physician_review_node(state: MedicalState) -> MedicalState:
    """
    Physician Review node - Human-in-the-Loop step.
    The physician reviews the diagnostic summary and provides treatment recommendations.
    
    This node creates an interruption point for human input.
    """
    diagnostic_summary = state.get("diagnostic_summary", "")
    interim_care = state.get("interim_care", "")
    physician_treatment = state.get("physician_treatment")
    
    if not physician_treatment:
        # Waiting for physician input - this is the interruption point
        return {
            **state,
            "messages": state.get("messages", []) + [
                {
                    "role": "system",
                    "content": f"""
REVUE MÉDICALE REQUISE
{'=' * 50}

{diagnostic_summary}

Recommandation intermédiaire: {interim_care}

INSTRUCTIONS POUR LE MÉDECIN:
Veuillez examiner la synthèse clinique et proposer un traitement ou une conduite à tenir.
Cette étape est obligatoire avant la génération du rapport final.
"""
                }
            ]
        }
    else:
        # Physician has provided treatment
        return {
            **state,
            "messages": state.get("messages", []) + [
                {"role": "assistant", "content": "Revue médicale terminée. Génération du rapport final en cours."}
            ]
        }
