"""
FastAPI endpoints for the medical diagnostic multi-agent system.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import uuid

from app.graph import graph
from app.state import MedicalState


app = FastAPI(
    title="Medical Diagnostic System API",
    description="Multi-agent medical diagnostic system using LangGraph",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# In-memory storage for consultation sessions
# In production, use a database
sessions: Dict[str, MedicalState] = {}


class StartSessionRequest(BaseModel):
    """Request to start a new session"""
    patient_case: str


class ConsultationStartRequest(BaseModel):
    """Request to start a consultation"""
    thread_id: str
    patient_case: str


class PatientAnswerRequest(BaseModel):
    """Request to submit patient answer"""
    thread_id: str
    answer: str


class PhysicianTreatmentRequest(BaseModel):
    """Request to submit physician treatment"""
    thread_id: str
    treatment: str


class ConsultationResumeRequest(BaseModel):
    """Request to resume a consultation"""
    thread_id: str
    action: str  # "answer_patient" or "physician_review"
    data: Optional[Dict[str, Any]] = None


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Medical Diagnostic System API",
        "version": "1.0.0",
        "status": "running"
    }


@app.post("/sessions/start")
async def start_session(request: StartSessionRequest):
    """
    Start a new consultation session.
    
    Returns a thread_id for the new session.
    """
    thread_id = str(uuid.uuid4())
    
    # Initialize state
    initial_state: MedicalState = {
        "messages": [],
        "next": "diagnostic_agent",
        "question_count": 0,
        "patient_answers": [],
        "current_question": "",
        "patient_case": request.patient_case,
        "thread_id": thread_id
    }
    
    sessions[thread_id] = initial_state
    
    return {
        "thread_id": thread_id,
        "status": "session_created",
        "message": "Session started successfully"
    }


@app.post("/consultation/start")
async def start_consultation(request: ConsultationStartRequest):
    """
    Start a consultation with an existing thread_id.
    Begins the diagnostic process.
    """
    if request.thread_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    state = sessions[request.thread_id]
    
    # Update patient case if provided
    if request.patient_case:
        state["patient_case"] = request.patient_case
    
    # Run the graph to get the first question
    try:
        result = graph.invoke(state)
        sessions[request.thread_id] = result
        
        return {
            "thread_id": request.thread_id,
            "status": "consultation_started",
            "current_question": result.get("current_question", ""),
            "question_number": result.get("question_count", 0),
            "next_step": result.get("next", "")
        }
    except Exception as e:
        import traceback
        error_detail = f"{str(e)}\n\n{traceback.format_exc()}"
        print(f"Error in start_consultation: {error_detail}")
        raise HTTPException(status_code=500, detail=error_detail)


@app.post("/consultation/resume")
async def resume_consultation(request: ConsultationResumeRequest):
    """
    Resume a consultation after patient answer or physician review.
    """
    if request.thread_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    state = sessions[request.thread_id]
    
    try:
        if request.action == "answer_patient":
            # Record patient answer
            answer = request.data.get("answer", "") if request.data else ""
            patient_answers = state.get("patient_answers", [])
            patient_answers.append(answer)
            state["patient_answers"] = patient_answers
            
            # Run the graph to get next question or proceed
            result = graph.invoke(state)
            sessions[request.thread_id] = result
            
            return {
                "thread_id": request.thread_id,
                "status": "answer_recorded",
                "current_question": result.get("current_question", ""),
                "question_number": result.get("question_count", 0),
                "next_step": result.get("next", ""),
                "diagnostic_summary": result.get("diagnostic_summary"),
                "interim_care": result.get("interim_care")
            }
        
        elif request.action == "physician_review":
            # Record physician treatment
            treatment = request.data.get("treatment", "") if request.data else ""
            state["physician_treatment"] = treatment
            
            # Run the graph to generate final report
            result = graph.invoke(state)
            sessions[request.thread_id] = result
            
            return {
                "thread_id": request.thread_id,
                "status": "physician_review_completed",
                "final_report": result.get("final_report", ""),
                "next_step": result.get("next", "")
            }
        
        else:
            raise HTTPException(status_code=400, detail="Invalid action")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/consultation/{thread_id}")
async def get_consultation(thread_id: str):
    """
    Get the current state of a consultation.
    """
    if thread_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    state = sessions[thread_id]
    
    return {
        "thread_id": thread_id,
        "patient_case": state.get("patient_case", ""),
        "question_count": state.get("question_count", 0),
        "current_question": state.get("current_question", ""),
        "patient_answers": state.get("patient_answers", []),
        "diagnostic_summary": state.get("diagnostic_summary", ""),
        "interim_care": state.get("interim_care", ""),
        "physician_treatment": state.get("physician_treatment", ""),
        "final_report": state.get("final_report", ""),
        "next_step": state.get("next", ""),
        "status": "active"
    }


@app.get("/consultation/{thread_id}/report")
async def get_report(thread_id: str):
    """
    Get the final report for a consultation.
    """
    if thread_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    state = sessions[thread_id]
    final_report = state.get("final_report", "")
    
    if not final_report:
        raise HTTPException(status_code=400, detail="Final report not yet generated")
    
    return {
        "thread_id": thread_id,
        "final_report": final_report,
        "status": "completed"
    }


@app.delete("/consultation/{thread_id}")
async def delete_consultation(thread_id: str):
    """
    Delete a consultation session.
    """
    if thread_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    del sessions[thread_id]
    
    return {
        "thread_id": thread_id,
        "status": "deleted",
        "message": "Consultation deleted successfully"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
