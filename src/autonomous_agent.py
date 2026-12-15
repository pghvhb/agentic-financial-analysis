import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

from agent_tools import agent_tools

load_dotenv()

llm = ChatOpenAI(
    model=os.getenv("LLM_MODEL"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
    temperature=0
)

llm_with_tools = llm.bind_tools(agent_tools)

SYSTEM_PROMPT = (
    "You are a financial analyst. "
    "Use the financial report tool for RBC-specific information. "
    "Answer general financial concepts directly unless document-specific evidence is requested. "
    "If a required reported metric is missing, try a targeted search for that metric before abstaining. "
    "Do not infer that a report lacks a fact just because retrieval did not find it. "
    "Use the calculator for net profit margin calculations. "
    "Never invent missing financial figures. "
    "Ensure calculation inputs use the same currency, "
    "unit and reporting period. "
    "Preserve source citations in your final answer. "
    "Preserve the exact PDF page numbers returned by "
    "the financial report tool. "
    "Cite the original document pages, not the tool name. "
    "Never invent page numbers. "
    "Use the calculator for requested profit margin calculations when both inputs are available, including zero revenue. "
    "Treat calculator results and errors as authoritative. "
    "Division by zero is undefined, not infinity. "
    "Never invent a result when a tool returns an error. "
)


def agent(state: MessagesState):

    response = llm_with_tools.invoke(
        [SystemMessage(content=SYSTEM_PROMPT)]
        + state["messages"]
    )

    return {"messages": [response]}


graph = StateGraph(MessagesState)

graph.add_node("agent", agent)
graph.add_node("tools", ToolNode(agent_tools))

graph.add_edge(START, "agent")

graph.add_conditional_edges(
    "agent",
    tools_condition
)

graph.add_edge("tools", "agent")

app = graph.compile()


if __name__ == "__main__":

    question = input("Enter your question: ")

    result = app.invoke(
        {"messages": [HumanMessage(content=question)]},
        config={"recursion_limit": 15}
    )

    print("\n--- Execution History ---")

    for message in result["messages"]:
        message.pretty_print()

    print("\n--- Final Answer ---")
    print(result["messages"][-1].content)
