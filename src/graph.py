from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import ToolNode , tools_condition
from langgraph.graph.state import StateGraph, START, END


class State(TypedDict):
    messages: Annotated[list,add_messages]




"""init chat model"""

llm= init_chat_model(
    model_provider="openai",
    model="gpt-4.1",
)


"""make nodes"""


def chatbot(state: State) -> State:
    message=llm.invoke(state["messages"])
    assert len(message.tool_calls)<=1
    return {"messages": [message]}
    

"""tool node"""

tool_node=ToolNode(tools=[])



"""graph definition"""
builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_node("tools", tool_node)



"""graph flow"""
builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot",tools_condition)
builder.add_edge("tools","chatbot")
builder.add_edge("chatbot",END)


"""create checkpointer for graph so that i can maintain memory"""
def create_checkpointer(cp):
    return builder.compile(checkpointer=cp)
