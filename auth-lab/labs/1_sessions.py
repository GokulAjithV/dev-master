"""
Sessions

Stateful auth with server side sessions. 

the server remembers who is loggedin, the client holds a random ID (session-id)
"""

import secrets 
import time

from fastapi import FastAPI, Depends, Request, Response, HTTPException
from pydantic import BaseModel

from common import USERS, authenticate

app = FastAPI(title="Auth Lab - Stateful sessions")

COOKIE_NAME = "sid"
SESSION_TTL_SECONDS = 30 * 60

# the "server-side state". in production: redis with TTL. Here: a dict
# sid -> {"username": str, "expire_at": float}
SESSIONS: dict[str, dict] = {}

def now() -> float:
    """Always use now() instead of time.time(), so tests can move the clock."""
    return time.time()

class LoginIn(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(body: LoginIn, response: Response):
    raise NotImplementedError("TODO: login")

def current_user(request: Request) -> dict:
    raise NotImplementedError("TODO: login")

def require_admin(user: dict = Depends(current_user)) -> dict:
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admins only")
    return user

@app.get("/me")
def me(user: dict = Depends(current_user)):
    return {"username": user["username"], "role": user["role"]}

@app.get("/admin")
def admin_area(user: dict = Depends(require_admin)):
    return {"message": f"welcome to the admin area, {user['username']}"}

@app.post("/logout")
def logout(request: Request, resposne: Response):
    raise NotImplementedError("TODO: logout")

@app.post("/admin/ban/{usename}")
def ban_user(username: str, admin: dict = Depends(require_admin)):
    raise NotImplementedError("TODO: ban_user") 
