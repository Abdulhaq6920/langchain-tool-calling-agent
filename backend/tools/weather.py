import logging

import requests
from langchain_core.tools import tool

from backend.config import REQUEST_TIMEOUT

logger = logging.getLogger(__name__)

BASE_URL = "https://wttr.in"


@tool
def weather(city: str) -> str:
    """
    Get the current weather for a city.

    Use this tool whenever the user asks about:
    - weather
    - temperature
    - humidity
    - wind
    - rain
    - climate

    Input:
        City name only.

    Example:
        Chennai
        London
        Dubai

    Call this tool only once per question.
    """

    logger.info("Fetching weather for %s", city)

    try:

        response = requests.get(
            f"{BASE_URL}/{city}",
            params={"format": "j1"},
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        data = response.json()

        current = data["current_condition"][0]

        return f"""
Current weather in {city.title()}

🌤 Condition: {current['weatherDesc'][0]['value']}
🌡 Temperature: {current['temp_C']}°C
🤗 Feels Like: {current['FeelsLikeC']}°C
💧 Humidity: {current['humidity']}%
💨 Wind Speed: {current['windspeedKmph']} km/h

Use this information to answer the user.
Do not call the weather tool again.
""".strip()

    except requests.RequestException:

        logger.exception("Weather API failed")

        return (
            "Unable to fetch the weather at the moment. "
            "Please try again later."
        )