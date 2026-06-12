from fastapi import FastAPI
from .db import init_db
from .routes import router as api_router

app = FastAPI(title="POS Prototype")
app.include_router(api_router, prefix="/api")


@app.on_event("startup")
def on_startup():
    init_db()
