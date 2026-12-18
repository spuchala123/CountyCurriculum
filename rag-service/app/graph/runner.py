import asyncio
from collections.abc import AsyncIterator
from typing import Any

from app.graph.graph import graph


async def run_chat(
    message: str, grade: int | None, subject: str | None
) -> AsyncIterator[tuple[str, Any]]:
    """Yield (event, payload) pairs: token* -> sources -> done."""
    result = await graph.ainvoke(
        {"question": message, "grade": grade, "subject": subject}
    )
    for word in result["answer"].split(" "):
        yield "token", {"text": word + " "}
        await asyncio.sleep(0)  # placeholder for real LLM streaming
    yield "sources", result.get("docs", [])
    yield "done", {}
