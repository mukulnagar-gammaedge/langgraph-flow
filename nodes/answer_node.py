def answer_node(state):
    question = state.get("question", "")
    context = state.get("context", "")
    return {"final_answer": f"Q: {question}\nA: {context}"}
