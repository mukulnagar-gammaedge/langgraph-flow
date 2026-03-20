
def decision_node(state):
    question = state.get("question", "").lower()
    if "weather" in question or "temperature" in question or "city" in question:
        route = "weather"
    else:
        route = "pdf"
    return {**state, "route": route}
