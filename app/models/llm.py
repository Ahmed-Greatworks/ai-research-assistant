from langchain_ollama import ChatOllama

def get_llm(
    model_name: str = "qwen3:4b",
    temperature: float = 0.2,
) -> ChatOllama:
    """Create and configure local chat model."""
    
    return ChatOllama(
        model=model_name,
        temperature=temperature,
        base_url="http://localhost:11434",
        num_ctx=4096,
        reasoning=False
    )