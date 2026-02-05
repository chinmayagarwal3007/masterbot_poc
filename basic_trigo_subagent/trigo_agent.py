from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from typing import TypedDict, List
from .tools import cos_no, sin_no, tan_no
from llm import llm

class MathState(TypedDict):
    messages: List

trigo_tools = [cos_no, sin_no, tan_no]
llm_with_tools = llm.bind_tools(trigo_tools)

def math_llm_node(state: MathState):
    response = llm_with_tools.invoke(state["messages"])
    print("Tool decision: ", response.additional_kwargs["function_call"]["name"])
    return {"messages": [response]}

tool_node = ToolNode(trigo_tools)

trigo_graph = StateGraph(MathState)
trigo_graph.add_node("llm", math_llm_node)
trigo_graph.add_node("tools", tool_node)

trigo_graph.add_edge("llm", "tools")
trigo_graph.add_edge("tools", END)

trigo_graph.set_entry_point("llm")

basic_trigo_graph = trigo_graph.compile()
