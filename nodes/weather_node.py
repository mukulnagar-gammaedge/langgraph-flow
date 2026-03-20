'''def weather_node(state):
    # Dummy weather fetch
    question = state.get("question", "")
    city = "Delhi" if "delhi" in question.lower() else "Unknown City"
    weather_info = f"The weather in {city} is sunny, 25°C."
    return {**state, "context": weather_info}'''

import os
import requests

def weather_node(state):
    question = state.get("question", "")
    city = "Delhi" if "delhi" in question.lower() else "Indore"

    api_key ="8f0fa81560b3ebfb676fea9d62fd5dbb"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url).json()

    if response.get("cod") != 200:
        weather_info = f"Could not fetch weather for {city}."
    else:
        desc = response["weather"][0]["description"]
        temp = response["main"]["temp"]
        weather_info = f"The weather in {city} is {desc}, {temp}°C."

    return {**state, "context": weather_info}
