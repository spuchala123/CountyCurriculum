"""LangGraph skeleton. Nodes are stubs; Phase 1 swaps in real retrieval + LLM."""
from langgraph.graph import END, START, StateGraph

from app.graph.state import RagState


def classify(state: RagState) -> RagState:
    q = state["question"].lower()
    intent = "this_week" if "this week" in q or "today" in q else "curriculum_lookup"
    return {"intent": intent}


def retrieve(state: RagState) -> RagState:
    # TODO(phase1): hybrid search (pgvector + BM25) with grade/subject filters.
    return {"docs": []}


def generate(state: RagState) -> RagState:
    if not state.get("docs"):
        return {
            "answer": (
                "I don't have any curriculum documents indexed yet, so I can't "
                "answer that with sources. (Scaffold response.)"
            )
        }
    return {"answer": "TODO: generate grounded answer with citations."}


def build_graph():
    g = StateGraph(RagState)
    g.add_node("classify", classify)
    g.add_node("retrieve", retrieve)
    g.add_node("generate", generate)
    g.add_edge(START, "classify")
    g.add_edge("classify", "retrieve")
    g.add_edge("retrieve", "generate")
    g.add_edge("generate", END)
    return g.compile()


graph = build_graph()
