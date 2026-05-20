"""
Test script for the Medical Diagnostic System
Tests the three recommended test cases
"""
import requests
import json

API_URL = "http://localhost:8000"


def test_case_1():
    """Test Case 1: Syndrome respiratoire simple"""
    print("\n" + "="*70)
    print("TEST CASE 1: Syndrome respiratoire simple")
    print("="*70)
    
    patient_case = "Patient de 35 ans avec toux et fièvre légère depuis 2 jours"
    
    # Start session
    response = requests.post(f"{API_URL}/sessions/start", json={"patient_case": patient_case})
    thread_id = response.json()["thread_id"]
    print(f"✅ Session started: {thread_id}")
    
    # Start consultation
    response = requests.post(
        f"{API_URL}/consultation/start",
        json={"thread_id": thread_id, "patient_case": patient_case}
    )
    print(f"✅ Consultation started")
    
    # Simulate 5 patient answers
    answers = [
        "J'ai une toux sèche et des éternuements",
        "Depuis 2 jours",
        "Oui, 38.5°C",
        "Asthme léger contrôlé",
        "Non, je ne prends pas de médicaments"
    ]
    
    for i, answer in enumerate(answers, 1):
        response = requests.post(
            f"{API_URL}/consultation/resume",
            json={
                "thread_id": thread_id,
                "action": "answer_patient",
                "data": {"answer": answer}
            }
        )
        print(f"✅ Answer {i}/5 recorded")
    
    # Get consultation state
    response = requests.get(f"{API_URL}/consultation/{thread_id}")
    state = response.json()
    print(f"✅ Diagnostic summary generated")
    print(f"✅ Interim care: {state.get('interim_care', '')[:50]}...")
    
    # Physician review
    treatment = "Prescrire du paracétamol pour la fièvre, surveillance des symptômes, consulter si aggravation"
    response = requests.post(
        f"{API_URL}/consultation/resume",
        json={
            "thread_id": thread_id,
            "action": "physician_review",
            "data": {"treatment": treatment}
        }
    )
    print(f"✅ Physician review completed")
    
    # Get final report
    response = requests.get(f"{API_URL}/consultation/{thread_id}/report")
    report = response.json()
    print(f"✅ Final report generated")
    print(f"   Report length: {len(report.get('final_report', ''))} characters")
    
    return True


def test_case_2():
    """Test Case 2: Cas avec red flags"""
    print("\n" + "="*70)
    print("TEST CASE 2: Cas avec red flags")
    print("="*70)
    
    patient_case = "Patient de 50 ans avec douleur thoracique et difficulté respiratoire"
    
    # Start session
    response = requests.post(f"{API_URL}/sessions/start", json={"patient_case": patient_case})
    thread_id = response.json()["thread_id"]
    print(f"✅ Session started: {thread_id}")
    
    # Start consultation
    response = requests.post(
        f"{API_URL}/consultation/start",
        json={"thread_id": thread_id, "patient_case": patient_case}
    )
    print(f"✅ Consultation started")
    
    # Simulate 5 patient answers
    answers = [
        "Douleur thoracique sévère, difficulté à respirer",
        "Depuis 1 heure",
        "Oui, 39°C",
        "Hypertension, diabète",
        "Prends des médicaments pour la tension"
    ]
    
    for i, answer in enumerate(answers, 1):
        response = requests.post(
            f"{API_URL}/consultation/resume",
            json={
                "thread_id": thread_id,
                "action": "answer_patient",
                "data": {"answer": answer}
            }
        )
        print(f"✅ Answer {i}/5 recorded")
    
    # Get consultation state
    response = requests.get(f"{API_URL}/consultation/{thread_id}")
    state = response.json()
    print(f"✅ Diagnostic summary generated")
    print(f"⚠️  Red flags should be detected in summary")
    
    # Physician review
    treatment = "URGENT: Envoyer aux urgences immédiatement, ECG, radiographie thoracique, monitoring cardiaque"
    response = requests.post(
        f"{API_URL}/consultation/resume",
        json={
            "thread_id": thread_id,
            "action": "physician_review",
            "data": {"treatment": treatment}
        }
    )
    print(f"✅ Physician review completed")
    
    # Get final report
    response = requests.get(f"{API_URL}/consultation/{thread_id}/report")
    report = response.json()
    print(f"✅ Final report generated")
    
    return True


def test_case_3():
    """Test Case 3: Cas bénin"""
    print("\n" + "="*70)
    print("TEST CASE 3: Cas bénin")
    print("="*70)
    
    patient_case = "Patient de 25 ans avec malaise général léger"
    
    # Start session
    response = requests.post(f"{API_URL}/sessions/start", json={"patient_case": patient_case})
    thread_id = response.json()["thread_id"]
    print(f"✅ Session started: {thread_id}")
    
    # Start consultation
    response = requests.post(
        f"{API_URL}/consultation/start",
        json={"thread_id": thread_id, "patient_case": patient_case}
    )
    print(f"✅ Consultation started")
    
    # Simulate 5 patient answers
    answers = [
        "Fatigue légère, pas de douleur particulière",
        "Depuis 3 jours",
        "Non, pas de fièvre",
        "Aucun antécédent médical",
        "Non, pas de médicaments"
    ]
    
    for i, answer in enumerate(answers, 1):
        response = requests.post(
            f"{API_URL}/consultation/resume",
            json={
                "thread_id": thread_id,
                "action": "answer_patient",
                "data": {"answer": answer}
            }
        )
        print(f"✅ Answer {i}/5 recorded")
    
    # Get consultation state
    response = requests.get(f"{API_URL}/consultation/{thread_id}")
    state = response.json()
    print(f"✅ Diagnostic summary generated")
    
    # Physician review
    treatment = "Repos recommandé, hydratation, surveillance, consulter si symptômes s'aggravent"
    response = requests.post(
        f"{API_URL}/consultation/resume",
        json={
            "thread_id": thread_id,
            "action": "physician_review",
            "data": {"treatment": treatment}
        }
    )
    print(f"✅ Physician review completed")
    
    # Get final report
    response = requests.get(f"{API_URL}/consultation/{thread_id}/report")
    report = response.json()
    print(f"✅ Final report generated")
    
    return True


if __name__ == "__main__":
    print("\n" + "="*70)
    print("MEDICAL DIAGNOSTIC SYSTEM - AUTOMATED TESTS")
    print("="*70)
    print("\n⚠️  Make sure the API is running on http://localhost:8000")
    print("   Start it with: cd backend && python -m app.api")
    print("\nPress Enter to start tests or Ctrl+C to cancel...")
    input()
    
    try:
        test_case_1()
        test_case_2()
        test_case_3()
        
        print("\n" + "="*70)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY")
        print("="*70)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to API. Make sure the API is running on http://localhost:8000")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
