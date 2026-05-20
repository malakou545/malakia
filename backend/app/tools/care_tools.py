from typing import Dict, Any
from langchain_core.tools import tool


@tool
def recommend_interim_care(symptoms: str) -> Dict[str, str]:
    """
    Generate an interim care recommendation based on symptoms.
    This provides general, prudent recommendations only.
    
    Args:
        symptoms: Description of patient symptoms
        
    Returns:
        Interim care recommendation
    """
    recommendations = [
        "Repos recommandé",
        "Hydratation abondante",
        "Surveillance des symptômes",
        "Consultation rapide en cas d'aggravation",
        "Éviter les efforts physiques intenses"
    ]
    
    return {
        "recommendation": " | ".join(recommendations),
        "disclaimer": "Cette recommandation est intermédiaire et ne remplace pas l'avis d'un médecin.",
        "status": "interim_care_generated"
    }


@tool
def check_red_flags(symptoms: str) -> Dict[str, Any]:
    """
    Check for red flags in patient symptoms that require immediate attention.
    
    Args:
        symptoms: Description of patient symptoms
        
    Returns:
        Dictionary with red flag assessment
    """
    red_flags_keywords = [
        "douleur thoracique",
        "difficulté respiratoire sévère",
        "perte de conscience",
        "fièvre très élevée",
        "confusion",
        "saignement important"
    ]
    
    symptoms_lower = symptoms.lower()
    found_flags = [flag for flag in red_flags_keywords if flag in symptoms_lower]
    
    return {
        "red_flags_detected": len(found_flags) > 0,
        "flags": found_flags,
        "urgent_attention_required": len(found_flags) > 0
    }
