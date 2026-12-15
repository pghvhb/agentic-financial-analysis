from typing import TypedDict

from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    question: str
    answer: str


def process_question(state: AgentState):
    return {
        "answer": f"You asked: {state['question']}"
    }


graph = StateGraph(AgentState)

graph.add_node("process", process_question)

graph.add_edge(START, "process")
graph.add_edge("process", END)

app = graph.compile()


if __name__ == "__main__":

    result = app.invoke({
        "question": "What was RBC's net income in 2025?"
    })

    print(result)
