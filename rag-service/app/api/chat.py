import json

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sse_starlette.sse import EventSourceResponse

from app.graph.runner import run_chat
from app.security import require_service_token

router = APIRouter(dependencies=[Depends(require_service_token)])


class ChatRequest(BaseModel):
    session_id: str | None = None
    message: str = Field(min_length=1, max_length=4000)
    grade: int | None = Field(default=None, ge=0, le=12)
    subject: str | None = None


@router.post("/chat/stream", response_class=EventSourceResponse)
async def chat_stream(req: ChatRequest) -> EventSourceResponse:
    async def events():
        try:
            async for event, payload in run_chat(req.message, req.grade, req.subject):
                yield {"event": event, "data": json.dumps(payload)}
        except Exception:  # surface a clean error event to the orchestrator
            yield {"event": "error", "data": json.dumps({"message": "internal error"})}

    return EventSourceResponse(events())
