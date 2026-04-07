from fastapi import APIRouter, Depends
from pomodoro.services.get_history import History

router = APIRouter()

@router.get("/")
def start_page():
    return "Hello man. Let's start track your goals together"

@router.get("/history")
def hystory_list(service: History = Depends()):
    return History.get_history()