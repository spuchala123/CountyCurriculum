from typing import TypedDict


class Source(TypedDict, total=False):
    title: str
    url: str
    snippet: str


class RagState(TypedDict, total=False):
    question: str
    grade: int | None
    subject: str | None
    intent: str
    docs: list[Source]
    answer: str
