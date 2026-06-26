from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END
# from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import requests
from os import getenv
import os

from typer import prompt
# ---------------------------------------------
# LLM
# ---------------------------------------------

OLLAMA_URL = getenv("OLLAMA_URL", "http://localhost:11434/api/v1/generate/completions") 
MODEL_NAME = getenv("OLLAMA_MODEL_NAME", "llama3:latest")

SYSTEM_PROMPT = '''You are a helpful assistant for executing tasks.'''

def llm_call(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    print(f"LLM Response: {response.text}")
    return response.json()["response"]
# ---------------------------------------------
# State Definition (TypedDict)
# ---------------------------------------------

class AgentState(TypedDict):
    user_input: str
    plan: List[str]
    current_step: int
    execution_results: List[str]
    final_response: str


# ---------------------------------------------
# Planner Node
# ---------------------------------------------

def planner_node(state: AgentState) -> Dict[str, Any]:

    user_input = state["user_input"]

    planner_prompt = f"""
    You are a planning agent.

    Break the following task into ordered execution steps.

    User Request:
    {user_input}

    Return only bullet points.
    """

    response = llm_call(planner_prompt)

    plan = [
        step.strip("- ").strip()
        for step in response.split("\n")
        if step.strip()
    ]

    return {
        "plan": plan,
        "current_step": 0,
        "execution_results": []
    }


# ---------------------------------------------
# Executor Node
# ---------------------------------------------

def executor_node(state: AgentState) -> Dict[str, Any]:

    plan = state["plan"]
    current_step = state["current_step"]
    execution_results = state["execution_results"]

    current_task = plan[current_step]

    executor_prompt = f"""
    Execute the following task:

    Task:
    {current_task}

    Provide concise execution output.
    """

    response = llm_call(executor_prompt)

    execution_results.append(
        f"Step {current_step + 1}: {response.strip()}"
    )

    return {
        "execution_results": execution_results,
        "current_step": current_step + 1
    }


# ---------------------------------------------
# Final Response Node
# ---------------------------------------------

def response_node(state: AgentState) -> Dict[str, Any]:

    results = "\n".join(state["execution_results"])

    response_prompt = f"""
    Create a final user-friendly response
    using the execution results below.

    Results:
    {results}
    """

    response = llm_call(response_prompt)

    return {
        "final_response": response.strip()
    }


# ---------------------------------------------
# Router Logic
# ---------------------------------------------

def should_continue(state: AgentState):

    if state["current_step"] < len(state["plan"]):
        return "executor"

    return "final_response"


# ---------------------------------------------
# Build LangGraph Workflow
# ---------------------------------------------

workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("planner", planner_node)
workflow.add_node("executor", executor_node)
workflow.add_node("final_response", response_node)

# Entry Point
workflow.set_entry_point("planner")

# Edges
workflow.add_conditional_edges(
    "planner",
    should_continue,
    {
        "executor": "executor",
        "final_response": "final_response"
    }
)

workflow.add_conditional_edges(
    "executor",
    should_continue,
    {
        "executor": "executor",
        "final_response": "final_response"
    }
)

workflow.add_edge("final_response", END)

# Compile Graph
graph = workflow.compile()


# ---------------------------------------------
# Run Workflow
# ---------------------------------------------

initial_state = {
    "user_input": "Create a plan for learning Generative AI",
    "plan": [],
    "current_step": 0,
    "execution_results": [],
    "final_response": ""
}

result = graph.invoke(initial_state)

print("\n========== FINAL RESPONSE ==========\n")
print(result["final_response"])