from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)
from app.models.llm import get_llm

def main():
    llm = get_llm()
    
    messages = [
        SystemMessage(
            content=(
                "You are a research assistant. "
                "Provide concise and accurate answers. "
                "If you are uncertain, say so."
            )
        ),
        HumanMessage(
            content="What is an AI agent?"
        )
    ]
    
    response = llm.invoke(messages)
    
    # print("Response Type:", type(response).__name__)
    # print("Response:", response.content)
    print(response.model_dump())
    
if __name__ == "__main__":
    main()