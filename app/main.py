from app.agents.research_agent import graph

def main():
    initial_state = {
        "question": "   What are the latest advancements in AI research?    ",
        "question_prepared": ""
    }
    
    result = graph.invoke(initial_state)
    
    print(result)
    
if __name__ == "__main__":
        main()