from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import get_db
from agent.orchestrator import create_plan, revise_existing_plan
from agent.memory import save_feedback, get_plan_details, get_progress

router = APIRouter(prefix="/api")


class PlanRequest(BaseModel):
    goal: str
    total_days: int = 30
    daily_hours: float = 3.0
    difficulty: str = "intermediate"


class FeedbackRequest(BaseModel):
    day_number: int
    completed: bool = False
    difficulty_rating: int = 3
    comments: str = ""


@router.post("/plan")
def create_learning_plan(req: PlanRequest):
    result = create_plan(req.goal, req.total_days, req.daily_hours, req.difficulty)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
    return result


@router.get("/plan/{plan_id}")
def get_plan(plan_id: int, db: Session = Depends(get_db)):
    plan = get_plan_details(db, plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    return plan


@router.post("/plan/{plan_id}/feedback")
def submit_feedback(plan_id: int, req: FeedbackRequest, db: Session = Depends(get_db)):
    plan = get_plan_details(db, plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    fb = save_feedback(db, plan_id, req.day_number, req.completed, req.difficulty_rating, req.comments)
    return {"status": "ok", "feedback_id": fb.id}


@router.post("/plan/{plan_id}/revise")
def revise_plan_endpoint(plan_id: int):
    result = revise_existing_plan(plan_id)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
    return result


@router.get("/plan/{plan_id}/progress")
def plan_progress(plan_id: int, db: Session = Depends(get_db)):
    plan = get_plan_details(db, plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    return get_progress(db, plan_id)
