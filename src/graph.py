"""
Graph definition for the agent
"""
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.graph.state import StateGraph, START, END
from langchain_core.messages import SystemMessage

from src.config import Config
from src.tools.tools import exec_os_command, create_file, read_file_content
from src.prompts import getSystemPrompt


class State(TypedDict):
    """State definition for the graph"""
    messages: Annotated[list, add_messages]


# Initialize chat model
llm = init_chat_model(
    model_provider="openai",
    model=Config.OPENAI_MODEL,
)

# Define available tools
tools = [exec_os_command, create_file, read_file_content]


def chatbot(state: State) -> State:
    """
    Chatbot node that processes user messages and decides on tool usage
    
    Args:
        state: Current conversation state
        
    Returns:
        Updated state with assistant's response
    """
    messages = state["messages"]
    
    # Add system prompt only if not already present
    if not any(isinstance(msg, SystemMessage) for msg in messages):
        sys_prompt = getSystemPrompt()
        messages = [SystemMessage(content=sys_prompt)] + messages
    
    # Bind tools to LLM
    llm_with_tools = llm.bind_tools(tools=tools)
    
    # Get response from LLM
    response = llm_with_tools.invoke(messages)
    
   
    if hasattr(response, 'tool_calls') and len(response.tool_calls) > 3:
       
        response.tool_calls = response.tool_calls[:3]
    
    return {"messages": [response]}



tool_node = ToolNode(tools=tools)


# Build the graph
builder = StateGraph(State)

# Add nodes
builder.add_node("chatbot", chatbot)
builder.add_node("tools", tool_node)

# Define edges
builder.add_edge(START, "chatbot")
builder.add_conditional_edges(
    "chatbot",
    tools_condition, 
)
builder.add_edge("tools", "chatbot")  


def create_graph(checkpointer=None):
    """
    Create and compile the graph
    
    Args:
        checkpointer: Optional checkpointer for persistence
        
    Returns:
        Compiled graph instance
    """
    if checkpointer:
        return builder.compile(checkpointer=checkpointer)
    return builder.compile()
