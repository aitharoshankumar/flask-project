from datetime import datetime
from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models import Task
from . import tasks_bp

def parse_due_date(value):
    if not value:
        return None
    # Expect ISO string: "2026-02-28T18:00:00"
    return datetime.fromisoformat(value)

@tasks_bp.get("")
@jwt_required()
def list_tasks():
    user_id = int(get_jwt_identity())
    tasks = Task.query.filter_by(user_id=user_id).order_by(Task.created_at.desc()).all()
    return {
        "items": [
            {
                "id": t.id,
                "title": t.title,
                "description": t.description,
                "status": t.status,
                "due_date": t.due_date.isoformat() if t.due_date else None,
                "created_at": t.created_at.isoformat(),
                "updated_at": t.updated_at.isoformat(),
            }
            for t in tasks
        ]
    }, 200

@tasks_bp.post("")
@jwt_required()
def create_task():
    user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}

    title = (data.get("title") or "").strip()
    if not title:
        return {"error": "title is required"}, 400

    task = Task(
        title=title,
        description=data.get("description"),
        status=data.get("status") or "todo",
        due_date=parse_due_date(data.get("due_date")),
        user_id=user_id,
    )
    db.session.add(task)
    db.session.commit()

    return {"message": "task created", "id": task.id}, 201

@tasks_bp.put("/<int:task_id>")
@jwt_required()
def update_task(task_id: int):
    user_id = int(get_jwt_identity())
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not task:
        return {"error": "task not found"}, 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        task.title = (data.get("title") or "").strip() or task.title
    if "description" in data:
        task.description = data.get("description")
    if "status" in data:
        task.status = data.get("status") or task.status
    if "due_date" in data:
        task.due_date = parse_due_date(data.get("due_date"))

    db.session.commit()
    return {"message": "task updated"}, 200

@tasks_bp.delete("/<int:task_id>")
@jwt_required()
def delete_task(task_id: int):
    user_id = int(get_jwt_identity())
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not task:
        return {"error": "task not found"}, 404

    db.session.delete(task)
    db.session.commit()
    return {"message": "task deleted"}, 200