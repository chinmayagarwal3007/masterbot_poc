from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from typing import TypedDict, List
from .tools import add_no, sub_no, multiply_no, divide_no
from llm import llm

class MathState(TypedDict):
    messages: List


math_tools = [add_no, sub_no, multiply_no, divide_no]
llm_with_tools = llm.bind_tools(math_tools)

def math_llm_node(state: MathState):
    response = llm_with_tools.invoke(state["messages"])
    print("Tool decision: ", response.additional_kwargs["function_call"]["name"])
    return {"messages": [response]}

tool_node = ToolNode(math_tools)

math_graph = StateGraph(MathState)
math_graph.add_node("llm", math_llm_node)
math_graph.add_node("tools", tool_node)

math_graph.add_edge("llm", "tools")
math_graph.add_edge("tools", END)

math_graph.set_entry_point("llm")

basic_maths_graph = math_graph.compile()
