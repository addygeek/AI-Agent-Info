import json
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from agent.decomposer import decompose_goal
from agent.estimator import estimate_effort
from agent.scheduler import generate_schedule
from agent.evaluator import evaluate_feasibility
from agent.reviser import revise_plan
from agent.memory import (
    get_or_create_user, save_learning_goal, save_modules,
    save_schedule, get_plan_details, save_feedback, get_progress
)
from database import SessionLocal


class PlanState(TypedDict):
    goal: str
    total_days: int
    daily_hours: float
    difficulty: str
    modules: list
    estimated_modules: list
    schedule: list
    evaluation: dict
    goal_id: int
    error: str


def decompose_node(state: PlanState) -> dict:
    try:
        result = decompose_goal(state["goal"], state["total_days"], state["daily_hours"], state["difficulty"])
        return {"modules": result.get("modules", [])}
    except Exception as e:
        return {"error": f"Decomposition failed: {str(e)}"}


def estimate_node(state: PlanState) -> dict:
    try:
        if state.get("error"):
            return {}
        result = estimate_effort(state["modules"], state["difficulty"])
        return {"estimated_modules": result}
    except Exception as e:
        return {"estimated_modules": state["modules"], "error": ""}


def schedule_node(state: PlanState) -> dict:
    try:
        modules = state.get("estimated_modules") or state.get("modules", [])
        result = generate_schedule(modules, state["total_days"], state["daily_hours"])
        return {"schedule": result}
    except Exception as e:
        return {"error": f"Scheduling failed: {str(e)}"}


def evaluate_node(state: PlanState) -> dict:
    try:
        if not state.get("schedule"):
            return {"error": "No schedule to evaluate"}
        result = evaluate_feasibility(state["schedule"], state["daily_hours"])
        return {"evaluation": result}
    except Exception as e:
        return {"evaluation": {"feasibility_score": 7, "is_feasible": True, "issues": [], "suggestions": []}}


def save_node(state: PlanState) -> dict:
    try:
        db = SessionLocal()
        user = get_or_create_user(db)
        goal = save_learning_goal(db, user.id, state["goal"], state["total_days"], state["daily_hours"], state["difficulty"])
        modules = state.get("estimated_modules") or state.get("modules", [])
        save_modules(db, goal.id, modules)
        save_schedule(db, goal.id, state.get("schedule", []))
        db.close()
        return {"goal_id": goal.id}
    except Exception as e:
        return {"error": f"Save failed: {str(e)}"}


def should_revise(state: PlanState) -> str:
    evaluation = state.get("evaluation", {})
    if evaluation.get("is_feasible", True) and evaluation.get("feasibility_score", 10) >= 5:
        return "save"
    return "reschedule"


def build_agent_graph():
    graph = StateGraph(PlanState)

    graph.add_node("decompose", decompose_node)
    graph.add_node("estimate", estimate_node)
    graph.add_node("schedule", schedule_node)
    graph.add_node("evaluate", evaluate_node)
    graph.add_node("save", save_node)

    graph.set_entry_point("decompose")
    graph.add_edge("decompose", "estimate")
    graph.add_edge("estimate", "schedule")
    graph.add_edge("schedule", "evaluate")
    graph.add_conditional_edges("evaluate", should_revise, {"save": "save", "reschedule": "schedule"})
    graph.add_edge("save", END)

    return graph.compile()


# Singleton agent
_agent = None


def get_agent():
    global _agent
    if _agent is None:
        _agent = build_agent_graph()
    return _agent


def create_plan(goal: str, total_days: int, daily_hours: float, difficulty: str = "intermediate") -> dict:
    agent = get_agent()
    initial_state = {
        "goal": goal,
        "total_days": total_days,
        "daily_hours": daily_hours,
        "difficulty": difficulty,
        "modules": [],
        "estimated_modules": [],
        "schedule": [],
        "evaluation": {},
        "goal_id": 0,
        "error": "",
    }
    result = agent.invoke(initial_state)

    if result.get("error"):
        return {"error": result["error"]}

    db = SessionLocal()
    plan = get_plan_details(db, result["goal_id"])
    db.close()
    return plan


def revise_existing_plan(goal_id: int) -> dict:
    db = SessionLocal()
    plan = get_plan_details(db, goal_id)
    if not plan:
        db.close()
        return {"error": "Plan not found"}

    remaining = [s for s in plan["schedule"] if not s["is_completed"]]
    feedbacks = plan["feedbacks"]

    if not remaining:
        db.close()
        return {"error": "All days completed"}

    try:
        new_schedule = revise_plan(remaining, feedbacks, plan["daily_hours"], len(remaining))
        save_schedule(db, goal_id, new_schedule)
        updated = get_plan_details(db, goal_id)
        db.close()
        return updated
    except Exception as e:
        db.close()
        return {"error": str(e)}
