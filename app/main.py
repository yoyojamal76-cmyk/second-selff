import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

APP_TOKEN = os.getenv("APP_ACCESS_TOKEN", "change-this-token")
BASE = Path(__file__).parent

app = FastAPI(title="SECOND SELF")

tasks = []
goals = []
approvals = []


class Item(BaseModel):
    title: str
    details: Optional[str] = ""


def authorize(authorization: Optional[str]):
    if not authorization or authorization != f"Bearer {APP_TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/health")
def health():
    return {"status": "ok", "app": "SECOND SELF"}


@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")


@app.get("/api/data")
def data(authorization: Optional[str] = Header(default=None)):
    authorize(authorization)
    return {"goals": goals, "tasks": tasks, "approvals": approvals}


@app.post("/api/goals")
def add_goal(item: Item, authorization: Optional[str] = Header(default=None)):
    authorize(authorization)
    goals.append({"title": item.title, "details": item.details})
    return {"ok": True}


@app.post("/api/tasks")
def add_task(item: Item, authorization: Optional[str] = Header(default=None)):
    authorize(authorization)
    tasks.append({"title": item.title, "details": item.details, "done": False})
    return {"ok": True}


@app.post("/api/approvals")
def request_approval(item: Item, authorization: Optional[str] = Header(default=None)):
    authorize(authorization)
    approvals.append({
        "title": item.title,
        "details": item.details,
        "status": "pending"
    })
    return {"ok": True}
