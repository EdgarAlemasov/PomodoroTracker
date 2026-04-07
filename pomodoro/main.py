from fastapi import FastAPI
from pomodoro.api.routers import router as api_router


def create_app():
    app = FastAPI(title="Pomodoro API")
    app.include_router(api_router)
    return app

app = create_app()