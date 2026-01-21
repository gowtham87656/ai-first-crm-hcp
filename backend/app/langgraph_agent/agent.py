from langgraph.graph import StateGraph
from typing import TypedDict
from app.langgraph_agent.tools import (
    log_interaction_tool,
    edit_interaction_tool,
    fetch_hcp_history_tool,
    sentiment_analysis_tool,
    followup_recommendation_tool
)

class AgentState(TypedDict):
    user_input: str
    intent: str
    result: dict

def run_agent(user_input: str):
    graph = StateGraph(AgentState)

    # Decide which tool to use
    def decide_tool(state):
        text = state["user_input"].lower()
        if "change" in text or "update" in text:
            return {"intent": "edit"}
        if "history" in text:
            return {"intent": "history"}
        if "sentiment" in text:
            return {"intent": "sentiment"}
        if "follow" in text or "next" in text:
            return {"intent": "followup"}
        return {"intent": "log"}

    def log_node(state):
        data = log_interaction_tool(state["user_input"])
        return {"result": data}

    def edit_node(state):
        original_data = {
            "doctor_name": "Dr Ramesh",
            "medicine_name": "Amoxicillin",
            "sentiment": "Positive",
            "summary": "Initial interaction"
        }
        updated = edit_interaction_tool(original_data, state["user_input"])
        return {"result": updated}

    def history_node(state):
        return {"result": fetch_hcp_history_tool("Dr Ramesh")}

    def sentiment_node(state):
        return {"result": sentiment_analysis_tool(state["user_input"])}

    def followup_node(state):
        return {
            "result": followup_recommendation_tool(state["user_input"])
        }

    graph.add_node("decide", decide_tool)
    graph.add_node("log", log_node)
    graph.add_node("edit", edit_node)
    graph.add_node("history", history_node)
    graph.add_node("sentiment", sentiment_node)
    graph.add_node("followup", followup_node)

    graph.set_entry_point("decide")
    graph.add_conditional_edges(
        "decide",
        lambda x: x["intent"],
        {
            "log": "log",
            "edit": "edit",
            "history": "history",
            "sentiment": "sentiment",
            "followup": "followup"
        }
    )

    graph.set_finish_point("log")
    graph.set_finish_point("edit")
    graph.set_finish_point("history")
    graph.set_finish_point("sentiment")
    graph.set_finish_point("followup")

    app = graph.compile()
    final_state = app.invoke({"user_input": user_input})
    return final_state["result"]
