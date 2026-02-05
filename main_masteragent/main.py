from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage
from typing import TypedDict, List
from basic_maths_subagent.math_agent import basic_maths_graph
from basic_trigo_subagent.trigo_agent import basic_trigo_graph
from llm import llm

router_llm = llm

def router(state):
    prompt = f"""
You are a router.
Decide which agent should answer:
- basic_maths
- basic_trigo

User query: {state["messages"][-1].content}

Respond with ONLY one word.
"""
    decision = router_llm.invoke(prompt).content.strip()
    print("Router decision: ", decision)
    return {"route": decision}


class MasterState(TypedDict):
    messages: List
    route: str

def call_maths(state):
    return basic_maths_graph.invoke(state)

def call_trig(state):
    return basic_trigo_graph.invoke(state)

master_graph = StateGraph(MasterState)

master_graph.add_node("router", router)
master_graph.add_node("maths", call_maths)
master_graph.add_node("trig", call_trig)

master_graph.add_conditional_edges(
    "router",
    lambda state: state["route"],
    {
        "basic_maths": "maths",
        "basic_trigo": "trig",
    },
)

master_graph.set_entry_point("router")
master_graph.add_edge("maths", END)
master_graph.add_edge("trig", END)

app = master_graph.compile()

if __name__ == "__main__":

    result = app.invoke(
        {
            "messages": [
                HumanMessage(content="What is 2 + 3?")
            ]
        }
    )

    print(result["messages"][-1].content)
