from fastapi import FastAPI

from app.api.controllers.language_controller import router as language_router


def create_app() -> FastAPI:
    app = FastAPI(title="Automata Theory API", version="1.0.0")
    app.include_router(language_router)
    return app


app = create_app()
