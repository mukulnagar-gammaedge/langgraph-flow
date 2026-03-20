from langgraph.graph import StateGraph
from nodes.input_node import input_node
from nodes.decision_node import decision_node
from nodes.weather_node import weather_node
from nodes.rag_node import rag_node
from nodes.answer_node import answer_node

def build_graph():
    graph = StateGraph(dict)

    # Add nodes
    graph.add_node("input", input_node)
    graph.add_node("decision", decision_node)
    graph.add_node("weather", weather_node)
    graph.add_node("rag", rag_node)
    graph.add_node("answer", answer_node)

    # Edges
    graph.add_edge("input", "decision")
    graph.add_conditional_edges(
        "decision",
        lambda state: state["route"],  # route decides next node
        {
            "weather": "weather",
            "pdf": "rag"
        }
    )

    #graph.add_edge("decision", "weather")
    #graph.add_edge("decision", "rag")
    graph.add_edge("weather", "answer")
    graph.add_edge("rag", "answer")

    # Entry and finish
    graph.set_entry_point("input")
    graph.set_finish_point("answer")

    return graph.compile()
