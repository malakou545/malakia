"""
Report Agent node for the medical diagnostic multi-agent system.
Generates the final structured report.
"""
from app.state import MedicalState


def report_agent_node(state: MedicalState) -> MedicalState:
    """
    Report Agent that generates the final structured report.
    """
    patient_case = state.get("patient_case", "")
    diagnostic_summary = state.get("diagnostic_summary", "")
    interim_care = state.get("interim_care", "")
    physician_treatment = state.get("physician_treatment", "")
    patient_answers = state.get("patient_answers", [])
    
    # Generate final report
    final_report = f"""
{'=' * 70}
RAPPORT MÉDICAL FINAL - ORIENTATION CLINIQUE PRÉLIMINAIRE
{'=' * 70}

DATE: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

1. INFORMATIONS PATIENT
{'-' * 70}
Cas initial: {patient_case}

2. COLLECTE D'INFORMATION
{'-' * 70}
Questions posées au patient:
"""
    
    for i, answer in enumerate(patient_answers, 1):
        final_report += f"   Q{i}. Réponse: {answer}\n"
    
    final_report += f"""
3. SYNTHÈSE CLINIQUE PRÉLIMINAIRE
{'-' * 70}
{diagnostic_summary}

4. RECOMMANDATION INTERMÉDIAIRE
{'-' * 70}
{interim_care}

5. REVUE MÉDICALE - TRAITEMENT PROPOSÉ
{'-' * 70}
{physician_treatment}

6. AVERTISSEMENT IMPORTANT
{'-' * 70}
⚠️  CE SYSTÈNE NE REMPLACE PAS UNE CONSULTATION MÉDICALE.
Ce rapport est une orientation clinique préliminaire générée par un système
d'intelligence artificielle à des fins académiques uniquement.
Toute décision médicale doit être prise par un professionnel de santé qualifié.

{'=' * 70}
FIN DU RAPPORT
{'=' * 70}
"""
    
    return {
        **state,
        "final_report": final_report,
        "next": "FINISH",
        "messages": state.get("messages", []) + [
            {"role": "assistant", "content": "Rapport final généré avec succès."}
        ]
    }
