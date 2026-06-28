# api_call_tool.py
# A tool that fetches data from a public REST API.
# This example uses the Open-Meteo weather API (no API key required).

import json
import urllib.request
from ibm_watsonx_orchestrate.agent_builder.tools import tool


@tool()
def get_current_weather(latitude: float, longitude: float) -> str:
    """Fetches the current temperature for a given geographic location using
    the Open-Meteo public weather API.

    Args:
        latitude (float): The latitude of the location, e.g. 52.52 for Berlin.
        longitude (float): The longitude of the location, e.g. 13.41 for Berlin.

    Returns:
        str: A human-readable string with the current temperature, or an error message.
    """
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        f"&current_weather=true"
    )

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode())
        weather = data.get("current_weather", {})
        temp = weather.get("temperature", "N/A")
        wind = weather.get("windspeed", "N/A")
        return (
            f"Current weather at ({latitude}, {longitude}): "
            f"Temperature {temp}°C, Wind speed {wind} km/h."
        )
    except Exception as e:
        return f"Error fetching weather data: {e}"
