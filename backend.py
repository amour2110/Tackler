"""
Task Tackler Backend API
A FastAPI backend for the Task Tackler application
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import datetime
import json
import os
from pathlib import Path

# Data models
class Task(BaseModel):
    id: Optional[int] = None
    title: str
    completed: bool = False
    priority: str = "Medium"
    created: Optional[datetime.datetime] = None
    due_date: Optional[datetime.datetime] = None

class Note(BaseModel):
    id: Optional[int] = None
    title: str
    content: str
    created: Optional[datetime.datetime] = None

class Streak(BaseModel):
    count: int = 0
    last: Optional[str] = None

class Achievement(BaseModel):
    id: str
    title: str
    description: str
    icon: str
    date: datetime.datetime

class Settings(BaseModel):
    theme: str = "dark"
    notifications: bool = True
    auto_save: bool = True
    cloud_sync: bool = False

# Initialize FastAPI app
app = FastAPI(
    title="Task Tackler API",
    description="A powerful task management and productivity API",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data storage (in production, use a real database)
DATA_FILE = "data.json"

def load_data():
    """Load data from JSON file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {
        "tasks": [],
        "notes": [],
        "streak": {"count": 0, "last": None},
        "achievements": [],
        "settings": {
            "theme": "dark",
            "notifications": True,
            "auto_save": True,
            "cloud_sync": False
        }
    }

def save_data(data):
    """Save data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, default=str, indent=2)

# API Routes

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Task Tackler API v2.0", "status": "running"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.datetime.now()}

# Tasks endpoints
@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    """Get all tasks"""
    data = load_data()
    return data["tasks"]

@app.post("/tasks", response_model=Task)
async def create_task(task: Task):
    """Create a new task"""
    data = load_data()
    
    # Generate ID
    task.id = len(data["tasks"]) + 1
    task.created = datetime.datetime.now()
    
    data["tasks"].append(task.dict())
    save_data(data)
    
    return task

@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """Get a specific task"""
    data = load_data()
    
    for task in data["tasks"]:
        if task["id"] == task_id:
            return task
    
    raise HTTPException(status_code=404, detail="Task not found")

@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, task: Task):
    """Update a task"""
    data = load_data()
    
    for i, existing_task in enumerate(data["tasks"]):
        if existing_task["id"] == task_id:
            task.id = task_id
            task.created = existing_task.get("created", datetime.datetime.now())
            data["tasks"][i] = task.dict()
            save_data(data)
            return task
    
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    data = load_data()
    
    for i, task in enumerate(data["tasks"]):
        if task["id"] == task_id:
            del data["tasks"][i]
            save_data(data)
            return {"message": "Task deleted successfully"}
    
    raise HTTPException(status_code=404, detail="Task not found")

@app.patch("/tasks/{task_id}/toggle")
async def toggle_task(task_id: int):
    """Toggle task completion status"""
    data = load_data()
    
    for task in data["tasks"]:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            save_data(data)
            return {"message": "Task toggled successfully", "completed": task["completed"]}
    
    raise HTTPException(status_code=404, detail="Task not found")

# Notes endpoints
@app.get("/notes", response_model=List[Note])
async def get_notes():
    """Get all notes"""
    data = load_data()
    return data["notes"]

@app.post("/notes", response_model=Note)
async def create_note(note: Note):
    """Create a new note"""
    data = load_data()
    
    # Generate ID
    note.id = len(data["notes"]) + 1
    note.created = datetime.datetime.now()
    
    data["notes"].append(note.dict())
    save_data(data)
    
    return note

@app.get("/notes/{note_id}", response_model=Note)
async def get_note(note_id: int):
    """Get a specific note"""
    data = load_data()
    
    for note in data["notes"]:
        if note["id"] == note_id:
            return note
    
    raise HTTPException(status_code=404, detail="Note not found")

@app.put("/notes/{note_id}", response_model=Note)
async def update_note(note_id: int, note: Note):
    """Update a note"""
    data = load_data()
    
    for i, existing_note in enumerate(data["notes"]):
        if existing_note["id"] == note_id:
            note.id = note_id
            note.created = existing_note.get("created", datetime.datetime.now())
            data["notes"][i] = note.dict()
            save_data(data)
            return note
    
    raise HTTPException(status_code=404, detail="Note not found")

@app.delete("/notes/{note_id}")
async def delete_note(note_id: int):
    """Delete a note"""
    data = load_data()
    
    for i, note in enumerate(data["notes"]):
        if note["id"] == note_id:
            del data["notes"][i]
            save_data(data)
            return {"message": "Note deleted successfully"}
    
    raise HTTPException(status_code=404, detail="Note not found")

# Streak endpoints
@app.get("/streak", response_model=Streak)
async def get_streak():
    """Get current streak"""
    data = load_data()
    return data["streak"]

@app.post("/streak/checkin")
async def checkin_streak():
    """Check in for streak"""
    data = load_data()
    streak = data["streak"]
    
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    
    if streak["last"] == today:
        return {"message": "Already checked in today", "streak": streak}
    
    if streak["last"] is None:
        streak["count"] = 1
    else:
        last_date = datetime.datetime.strptime(streak["last"], "%Y-%m-%d")
        today_date = datetime.datetime.strptime(today, "%Y-%m-%d")
        days_diff = (today_date - last_date).days
        
        if days_diff == 1:
            streak["count"] += 1
        else:
            streak["count"] = 1
    
    streak["last"] = today
    data["streak"] = streak
    save_data(data)
    
    return {"message": "Check-in successful", "streak": streak}

@app.post("/streak/reset")
async def reset_streak():
    """Reset streak"""
    data = load_data()
    data["streak"] = {"count": 0, "last": None}
    save_data(data)
    
    return {"message": "Streak reset successfully"}

# Achievements endpoints
@app.get("/achievements", response_model=List[Achievement])
async def get_achievements():
    """Get all achievements"""
    data = load_data()
    return data["achievements"]

@app.post("/achievements", response_model=Achievement)
async def create_achievement(achievement: Achievement):
    """Create a new achievement"""
    data = load_data()
    
    achievement.date = datetime.datetime.now()
    data["achievements"].append(achievement.dict())
    save_data(data)
    
    return achievement

# Settings endpoints
@app.get("/settings", response_model=Settings)
async def get_settings():
    """Get current settings"""
    data = load_data()
    return data["settings"]

@app.put("/settings", response_model=Settings)
async def update_settings(settings: Settings):
    """Update settings"""
    data = load_data()
    data["settings"] = settings.dict()
    save_data(data)
    
    return settings

# Analytics endpoints
@app.get("/analytics/summary")
async def get_analytics_summary():
    """Get analytics summary"""
    data = load_data()
    
    tasks = data["tasks"]
    completed_tasks = [task for task in tasks if task["completed"]]
    
    return {
        "total_tasks": len(tasks),
        "completed_tasks": len(completed_tasks),
        "pending_tasks": len(tasks) - len(completed_tasks),
        "completion_rate": len(completed_tasks) / max(len(tasks), 1) * 100,
        "current_streak": data["streak"]["count"],
        "total_notes": len(data["notes"]),
        "total_achievements": len(data["achievements"])
    }

@app.get("/analytics/tasks-by-priority")
async def get_tasks_by_priority():
    """Get task distribution by priority"""
    data = load_data()
    
    priority_counts = {}
    for task in data["tasks"]:
        priority = task.get("priority", "Medium")
        priority_counts[priority] = priority_counts.get(priority, 0) + 1
    
    return priority_counts

# Data export/import endpoints
@app.get("/export")
async def export_data():
    """Export all data"""
    data = load_data()
    data["export_date"] = datetime.datetime.now().isoformat()
    data["version"] = "2.0.0"
    
    return data

@app.post("/import")
async def import_data(import_data: dict):
    """Import data"""
    # Validate required fields
    required_fields = ["tasks", "notes", "streak", "achievements", "settings"]
    for field in required_fields:
        if field not in import_data:
            raise HTTPException(status_code=400, detail=f"Missing required field: {field}")
    
    save_data(import_data)
    return {"message": "Data imported successfully"}

# Search endpoints
@app.get("/search")
async def search(query: str):
    """Search tasks and notes"""
    data = load_data()
    query_lower = query.lower()
    
    matching_tasks = [
        task for task in data["tasks"]
        if query_lower in task["title"].lower()
    ]
    
    matching_notes = [
        note for note in data["notes"]
        if query_lower in note["title"].lower() or query_lower in note["content"].lower()
    ]
    
    return {
        "tasks": matching_tasks,
        "notes": matching_notes,
        "query": query
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
