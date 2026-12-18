from fastapi import FastAPI

from app.api import chat, health

app = FastAPI(title="FCPS RAG Service", version="0.1.0")
app.include_router(health.router)
app.include_router(chat.router, prefix="/v1")
