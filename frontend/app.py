"""
Streamlit frontend for the Medical Diagnostic System.
Provides a user interface for the multi-agent medical consultation workflow.
"""
import streamlit as st
import requests
import json

# Configuration
API_URL = "http://localhost:8000"

# Page configuration
st.set_page_config(
    page_title="Système de Diagnostic Médical",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffc107;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #28a745;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #17a2b8;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


def start_session(patient_case: str):
    """Start a new consultation session"""
    try:
        response = requests.post(
            f"{API_URL}/sessions/start",
            json={"patient_case": patient_case}
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Erreur: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")
        return None


def start_consultation(thread_id: str, patient_case: str):
    """Start the consultation process"""
    try:
        response = requests.post(
            f"{API_URL}/consultation/start",
            json={"thread_id": thread_id, "patient_case": patient_case}
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Erreur: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")
        return None


def submit_patient_answer(thread_id: str, answer: str):
    """Submit patient answer"""
    try:
        response = requests.post(
            f"{API_URL}/consultation/resume",
            json={
                "thread_id": thread_id,
                "action": "answer_patient",
                "data": {"answer": answer}
            }
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Erreur: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")
        return None


def submit_physician_treatment(thread_id: str, treatment: str):
    """Submit physician treatment"""
    try:
        response = requests.post(
            f"{API_URL}/consultation/resume",
            json={
                "thread_id": thread_id,
                "action": "physician_review",
                "data": {"treatment": treatment}
            }
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Erreur: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")
        return None


def get_consultation(thread_id: str):
    """Get consultation state"""
    try:
        response = requests.get(f"{API_URL}/consultation/{thread_id}")
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Erreur: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")
        return None


def get_report(thread_id: str):
    """Get final report"""
    try:
        response = requests.get(f"{API_URL}/consultation/{thread_id}/report")
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Erreur: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Erreur de connexion à l'API: {e}")
        return None


# Main application
def main():
    # Header
    st.markdown('<div class="main-header">🏥 Système de Diagnostic Médical</div>', unsafe_allow_html=True)
    
    # Disclaimer
    st.markdown("""
    <div class="warning-box">
    <strong>⚠️ AVERTISSEMENT IMPORTANT</strong><br>
    Ce système est un exercice académique et ne constitue pas un dispositif médical.
    Il ne fournit pas de diagnostic définitif et ne remplace pas une consultation médicale.
    Toute décision médicale doit être prise par un professionnel de santé qualifié.
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("Navigation")
    
    # Initialize session state
    if "thread_id" not in st.session_state:
        st.session_state.thread_id = None
    if "current_step" not in st.session_state:
        st.session_state.current_step = "start"
    if "patient_case" not in st.session_state:
        st.session_state.patient_case = ""
    if "question_count" not in st.session_state:
        st.session_state.question_count = 0
    if "patient_answers" not in st.session_state:
        st.session_state.patient_answers = []
    
    # Step 1: Start consultation
    if st.session_state.current_step == "start":
        st.header("Écran 1: Saisie du cas initial patient")
        
        patient_case = st.text_area(
            "Décrivez le cas du patient:",
            placeholder="Ex: Patient de 45 ans présentant des symptômes respiratoires depuis 3 jours...",
            height=150
        )
        
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("Démarrer la consultation", type="primary", use_container_width=True):
                if patient_case:
                    session_result = start_session(patient_case)
                    if session_result:
                        st.session_state.thread_id = session_result["thread_id"]
                        st.session_state.patient_case = patient_case
                        
                        # Start consultation
                        consult_result = start_consultation(
                            st.session_state.thread_id,
                            patient_case
                        )
                        if consult_result:
                            st.session_state.current_step = "questions"
                            st.session_state.question_count = consult_result.get("question_number", 0)
                            st.rerun()
                else:
                    st.warning("Veuillez décrire le cas du patient.")
    
    # Step 2: Patient questions
    elif st.session_state.current_step == "questions":
        st.header("Écran 2: Questions/Réponses Patient")
        
        # Refresh consultation state
        consult_state = get_consultation(st.session_state.thread_id)
        if consult_state:
            current_question = consult_state.get("current_question", "")
            question_number = consult_state.get("question_count", 0)
            
            st.info(f"Question {question_number}/5")
            st.markdown(f"**{current_question}**")
            
            answer = st.text_area(
                "Réponse du patient:",
                placeholder="Entrez la réponse du patient...",
                height=100
            )
            
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("Soumettre la réponse", type="primary", use_container_width=True):
                    if answer:
                        result = submit_patient_answer(
                            st.session_state.thread_id,
                            answer
                        )
                        if result:
                            st.session_state.patient_answers.append(answer)
                            st.session_state.question_count = result.get("question_number", 0)
                            
                            # Check if all questions are done
                            if result.get("diagnostic_summary"):
                                st.session_state.current_step = "physician_review"
                                st.rerun()
                            else:
                                st.rerun()
                    else:
                        st.warning("Veuillez entrer une réponse.")
            
            with col2:
                if st.button("Réinitialiser", use_container_width=True):
                    st.session_state.current_step = "start"
                    st.session_state.thread_id = None
                    st.session_state.patient_answers = []
                    st.rerun()
    
    # Step 3: Physician review
    elif st.session_state.current_step == "physician_review":
        st.header("Écran 3: Revue Médecin Traitant")
        
        # Get consultation state
        consult_state = get_consultation(st.session_state.thread_id)
        if consult_state:
            diagnostic_summary = consult_state.get("diagnostic_summary", "")
            interim_care = consult_state.get("interim_care", "")
            
            st.subheader("Synthèse Clinique Préliminaire")
            st.markdown(diagnostic_summary)
            
            st.subheader("Recommandation Intermédiaire")
            st.info(interim_care)
            
            st.markdown("---")
            st.subheader("Revue du Médecin Traitant")
            st.warning("Cette étape représente l'intervention du médecin traitant (Human-in-the-Loop)")
            
            physician_treatment = st.text_area(
                "Proposez un traitement ou une conduite à tenir:",
                placeholder="Ex: Prescrire des antibiotiques, recommander du repos, demander des examens complémentaires...",
                height=150
            )
            
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("Valider et générer le rapport", type="primary", use_container_width=True):
                    if physician_treatment:
                        result = submit_physician_treatment(
                            st.session_state.thread_id,
                            physician_treatment
                        )
                        if result:
                            st.session_state.current_step = "report"
                            st.rerun()
                    else:
                        st.warning("Veuillez proposer un traitement.")
            
            with col2:
                if st.button("Annuler", use_container_width=True):
                    st.session_state.current_step = "start"
                    st.session_state.thread_id = None
                    st.session_state.patient_answers = []
                    st.rerun()
    
    # Step 4: Final report
    elif st.session_state.current_step == "report":
        st.header("Écran 4: Rapport Final")
        
        # Get final report
        report_result = get_report(st.session_state.thread_id)
        if report_result:
            final_report = report_result.get("final_report", "")
            
            st.markdown(final_report)
            
            st.markdown("---")
            
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("Nouvelle consultation", type="primary", use_container_width=True):
                    st.session_state.current_step = "start"
                    st.session_state.thread_id = None
                    st.session_state.patient_answers = []
                    st.rerun()
            
            with col2:
                if st.button("Télécharger le rapport", use_container_width=True):
                    st.download_button(
                        label="Télécharger",
                        data=final_report,
                        file_name=f"rapport_medical_{st.session_state.thread_id}.txt",
                        mime="text/plain"
                    )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem;">
    Système Multi-Agents Médical avec LangGraph - Projet Académique<br>
    Pr. Mohamed YOUSSFI
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
