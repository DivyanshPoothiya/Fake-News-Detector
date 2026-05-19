import os
import sys

from fastapi import FastAPI

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.middleware import register_middleware
from backend.routes import router

app = FastAPI(title="Fake News Detection API")


register_middleware(app)


app.include_router(router)
