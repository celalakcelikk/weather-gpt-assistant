"""
Constants used throughout the Weather GPT Assistant application.

This module defines available models, callable tools, function bindings,
and default chat message templates used in the assistant's interactions.
"""
from src.utils.prompts import TODAY_WEATHER_PROMPT, FORECAST_WEATHER_PROMPT
from src.services.tools.weather import get_today_weather, get_forecast_weather

"""list of str: Available OpenAI model names supported by the assistant."""
MODELS = ["gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "gpt-4", "gpt-3.5-turbo", "gpt-3.5"]

"""dict: Mapping of internal tool function names to human-readable descriptions."""
TOOLS_NAMES_JSON = {
    "add_task": "Adding Task",
    "schedule_meeting": "Schedule Meeting"
}

"""list: Tool schema definitions imported from prompts to support function calling."""
FUNC_TOOLS = [TODAY_WEATHER_PROMPT, FORECAST_WEATHER_PROMPT]

"""dict: Mapping of function names to their callable implementations."""
FUNCS_JSON = {
    "get_today_weather": get_today_weather, 
    "get_forecast_weather": get_forecast_weather
}

"""dict: Default message format templates used to record assistant/user interactions."""
CHATBOT_MESSAGE_SAVE_FORMAT = {
        "role": "assistant",
        "content": "",
        "meta": None,
    }
USER_MESSAGE_SAVE_FORMAT = {
        "role": "user",
        "content": ""
    }
CHATBOT_FIRST_MESSAGE = CHATBOT_MESSAGE_SAVE_FORMAT.copy()
CHATBOT_FIRST_MESSAGE["content"] = (
                    "👋 Hello! I'm your AI Weather Assistant."
                    "\n\n🌤️ Ask me what to wear, what to do, or what to avoid based on the weather."
                    "\n\n📍Try asking: *What should I wear in Istanbul today?* <-> *What should I wear in New York over the next 3 days?*"
                )

CHAT_FIRST_MESSAGE = [
    CHATBOT_FIRST_MESSAGE
        ]
