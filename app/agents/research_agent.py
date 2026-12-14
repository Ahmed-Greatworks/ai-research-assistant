from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class ResearchState(TypedDict):
    """
    Represents the current state of the research
    assistant workflow.
    """
    question: str
    question_prepared: str
    
    
def prepare_question(state: ResearchState) -> dict:
    """
    Prepares the research question for processing by the agent.

    Args:
        state (ResearchState): The current state of the research project.
    """
    
    question = state["question"]
    
    cleaned_question = question.strip()
    
    if not cleaned_question:
        raise ValueError("Research question cannot be empty.")
    
    return {
        "question_prepared": cleaned_question
    }
    
builder = StateGraph(ResearchState)

builder.add_node("prepare_question", prepare_question)

builder.add_edge(START, "prepare_question")

builder.add_edge("prepare_question", END)

graph = builder.compile()