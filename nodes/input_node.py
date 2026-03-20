def input_node(state):
    question = state.get("question", "")
    return {**state, "question": question}
