from sqlalchemy.orm import Session
from database import User, LearningGoal, Module, DaySchedule, Feedback, UserProgress
from datetime import datetime
import json


def get_or_create_user(db: Session, username: str = "default_user") -> User:
    user = db.query(User).filter(User.username == username).first()
    if not user:
        user = User(username=username)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


def save_learning_goal(db: Session, user_id: int, goal_text: str, total_days: int, daily_hours: float, difficulty: str = "intermediate") -> LearningGoal:
    goal = LearningGoal(
        user_id=user_id, goal_text=goal_text,
        total_days=total_days, daily_hours=daily_hours, difficulty=difficulty
    )
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


def save_modules(db: Session, goal_id: int, modules: list[dict]):
    for i, m in enumerate(modules):
        module = Module(
            goal_id=goal_id, name=m["name"],
            subtopics=json.dumps(m.get("subtopics", [])),
            estimated_hours=m.get("estimated_hours", 0),
            order=m.get("order", i + 1)
        )
        db.add(module)
    db.commit()


def save_schedule(db: Session, goal_id: int, schedule: list[dict]):
    # Clear existing schedule
    db.query(DaySchedule).filter(DaySchedule.goal_id == goal_id).delete()
    for day in schedule:
        ds = DaySchedule(
            goal_id=goal_id, day_number=day.get("day", 0),
            topic=day.get("topic", ""), subtopics=day.get("subtopics", ""),
            hours=day.get("hours", 0), difficulty=day.get("difficulty", "medium")
        )
        db.add(ds)
    db.commit()


def save_feedback(db: Session, goal_id: int, day_number: int, completed: bool, difficulty_rating: int, comments: str) -> Feedback:
    fb = Feedback(
        goal_id=goal_id, day_number=day_number,
        completed=completed, difficulty_rating=difficulty_rating, comments=comments
    )
    db.add(fb)
    db.commit()
    db.refresh(fb)
    return fb


def get_plan_details(db: Session, goal_id: int) -> dict:
    goal = db.query(LearningGoal).filter(LearningGoal.id == goal_id).first()
    if not goal:
        return None
    modules = db.query(Module).filter(Module.goal_id == goal_id).order_by(Module.order).all()
    schedule = db.query(DaySchedule).filter(DaySchedule.goal_id == goal_id).order_by(DaySchedule.day_number).all()
    feedbacks = db.query(Feedback).filter(Feedback.goal_id == goal_id).all()

    return {
        "id": goal.id,
        "goal": goal.goal_text,
        "total_days": goal.total_days,
        "daily_hours": goal.daily_hours,
        "difficulty": goal.difficulty,
        "modules": [{"name": m.name, "subtopics": json.loads(m.subtopics), "estimated_hours": m.estimated_hours, "order": m.order, "is_completed": m.is_completed} for m in modules],
        "schedule": [{"day": s.day_number, "topic": s.topic, "subtopics": s.subtopics, "hours": s.hours, "difficulty": s.difficulty, "is_completed": s.is_completed} for s in schedule],
        "feedbacks": [{"day": f.day_number, "completed": f.completed, "difficulty_rating": f.difficulty_rating, "comments": f.comments} for f in feedbacks],
    }


def get_progress(db: Session, goal_id: int) -> dict:
    schedule = db.query(DaySchedule).filter(DaySchedule.goal_id == goal_id).all()
    feedbacks = db.query(Feedback).filter(Feedback.goal_id == goal_id).all()

    total_days = len(schedule)
    completed_days = sum(1 for f in feedbacks if f.completed)
    total_hours = sum(s.hours for s in schedule)
    completed_hours = sum(s.hours for s in schedule if s.is_completed)
    avg_difficulty = sum(f.difficulty_rating for f in feedbacks) / len(feedbacks) if feedbacks else 0

    return {
        "total_days": total_days,
        "completed_days": completed_days,
        "completion_percentage": round(completed_days / total_days * 100, 1) if total_days else 0,
        "total_hours": total_hours,
        "completed_hours": completed_hours,
        "average_difficulty_rating": round(avg_difficulty, 1),
    }
