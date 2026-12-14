import pytest
from app.agents.research_agent import (
    prepare_question,
    graph
)

@pytest.mark.parametrize(
    "question, expected", 
    [
        ("What is AI?", "What is AI?"),
        ("  What is AI?  ", "What is AI?"),
        ("\nWhat is AI?\n", "What is AI?")
    ]
)
def test_prepare_question(question, expected):
    state = {
        "question": question,
        "question_prepared": ""
    }

    result = prepare_question(state)
    
    assert result["question_prepared"] == expected
    
def test_graph_execution():
    initial_state = {
        "question": "   What are the latest advancements in AI research?    ",
        "question_prepared": ""
    }
    
    result = graph.invoke(initial_state)
    
    assert result["question_prepared"] == "What are the latest advancements in AI research?"
    assert result["question"] == initial_state["question"]

@pytest.mark.parametrize(
    "question",
    [
        "",
        "   "
    ]
)    
def test_prepare_question_invalid_input(question):
    state = {
        "question": question,
        "question_prepared": ""
    }
    
    with pytest.raises(ValueError, match=r"^Research question cannot be empty\.$"):
        prepare_question(state)