import sys
from pathlib import Path
from typing import TypedDict, Literal

from langgraph.graph import StateGraph, START, END
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from rag import answer_question, client, MODEL_NAME


class AgentState(TypedDict):
    question: str
    route: str
    answer: str


def route_question(state: AgentState):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "Classify the question into one category: "
                    "'rag' if it requires information from "
                    "the RBC annual report, or "
                    "'direct' if it is a general question. "
                    "Return only the category name."
                )
            },
            {
                "role": "user",
                "content": state["question"]
            }
        ],
        temperature=0,
        max_completion_tokens=512
    )

    route = response.choices[0].message.content.strip().lower()

    if route not in ("rag", "direct"):
        route = "rag"

    print(f"\nSelected route: {route}")

    return {"route": route}


def select_route(state: AgentState) -> Literal["rag", "direct"]:
    return state["route"]


def retrieve_and_answer(state: AgentState):
    return {
        "answer": answer_question(state["question"])
    }


def direct_answer(state: AgentState):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a financial assistant. "
                    "Answer general conceptual questions. "
                    "Do not invent company-specific financial figures."
                )
            },
            {
                "role": "user",
                "content": state["question"]
            }
        ],
        temperature=0.2,
        max_completion_tokens=1024
    )

    return {
        "answer": response.choices[0].message.content
    }


graph = StateGraph(AgentState)

graph.add_node("router", route_question)
graph.add_node("rag", retrieve_and_answer)
graph.add_node("direct", direct_answer)

graph.add_edge(START, "router")

graph.add_conditional_edges(
    "router",
    select_route
)

graph.add_edge("rag", END)
graph.add_edge("direct", END)

app = graph.compile()


if __name__ == "__main__":

    question = input("Enter your question: ")

    result = app.invoke({"question": question})

    print("\n--- Answer ---")
    print(result["answer"])
