from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from constants import FRONT_URL

def create_app() -> FastAPI:
    app = FastAPI()

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[FRONT_URL],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return app
