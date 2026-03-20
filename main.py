from graph import build_graph

def run():
    graph = build_graph()
    # Example: weather question
    result1 = graph.invoke({"question": "What's the weather in Delhi?"})
    print("Weather Result:", result1)

    # Example: pdf question
    result2 = graph.invoke({"question": "What is PDF ?."})
    print("PDF Result:", result2)

if __name__ == "__main__":
    run()
