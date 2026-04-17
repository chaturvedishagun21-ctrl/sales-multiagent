from typing import TypedDict, Optional
from langgraph.graph import StateGraph
from agents.planner import planner_agent
from agents.researcher import research_agent
from agents.executor import execution_agent


class AgentState(TypedDict):
    input: str
    plan: Optional[str]
    research: Optional[str]
    result: Optional[str]


builder = StateGraph(AgentState)

builder.add_node("planner", planner_agent)
builder.add_node("researcher", research_agent)
builder.add_node("executor", execution_agent)

builder.set_entry_point("planner")
builder.add_edge("planner", "researcher")
builder.add_edge("researcher", "executor")

graph = builder.compile()
