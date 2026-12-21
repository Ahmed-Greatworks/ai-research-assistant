from langchain_ollama import ChatOllama
import pytest
from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from app.models.llm import get_llm

def test_get_llm_returns_chat_model():
    llm = get_llm()
    
    assert isinstance(llm, ChatOllama)
    
    
def test_default_model_configuration():
    llm = get_llm()
    
    assert llm.model == "qwen3:4b"
    assert llm.temperature == 0.2
    assert llm.num_ctx == 4096
    
def test_custom_temperature():
    llm = get_llm(temperature=0.7)
    
    assert llm.temperature == 0.7
    
@pytest.mark.integration
def test_local_model_inference():
    llm = get_llm()
    
    response = llm.invoke([
        HumanMessage(
            content=("What's 2 + 2? Answer briefly")
        )
    ])
    
    assert isinstance(response, AIMessage)
    assert isinstance(response.content, str)
    assert response.content.strip()