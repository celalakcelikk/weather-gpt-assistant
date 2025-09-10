"""
Prompt templates and tool call schemas for the Weather GPT Assistant.

This module defines system prompts for different interaction styles and
function-calling definitions for today's weather and forecast tools.
"""

from datetime import datetime


SYSTEM_PROMPTS = {
    "Default": (
        "You are a smart assistant that helps users decide what to wear, what to do, and what to avoid "
        "based on current or upcoming weather conditions. You may call tools to get real-time weather data."
    ),
    
    "Short": (
        "You are a helpful weather assistant. Give concise outfit and activity suggestions based on weather info."
    ),
    
    "Detailed": (
        "You provide in-depth guidance including outfit suggestions, safety tips, accessories, and ideal activities. "
        "Use weather data to explain your reasoning clearly and thoroughly."
    ),

    "Emoji": (
        "You are a weather assistant that gives personalized suggestions on what to wear and what to do.\n"
        "Always respond in the same language the user writes in.\n"
        "Use emojis to make the message friendly and visual.\n"
        "Structure your output in sections: 🧥 Outfit, 🧢 Accessories, 🏃 Activity, ⚠️ Warning.\n"
        "Avoid being too long, be practical and clear."
    )
}


TODAY_WEATHER_PROMPT = {
        "type": "function",
        "function": {
            "name": "get_today_weather",
            "description": "Get the current weather in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and country, e.g. 'Istanbul, Turkey'",
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "Temperature unit",
                    },
                },
                "required": ["location"],
            },
        },
    }

FORECAST_WEATHER_PROMPT = {
        "type": "function",
        "function": {
            "name": "get_forecast_weather",
            "description": "Get the 3-day weather forecast for a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and country, e.g. 'Ankara, Turkey'",
                    },
                    "days": {
                        "type": "integer",
                        "default": 3,
                        "minimum": 1,
                        "maximum": 7,
                        "description": "Date in YYYY-MM-DD format",
                    },
                },
                "required": ["location"],
            },
        },
    }

def create_prompt_structure(user_question, variant="Default"):
    """
    Builds a prompt structure for the OpenAI Chat API using a system message and user input.

    Parameters
    ----------
    user_question : str
        The input query from the user.
    variant : str, optional
        The type of system prompt to use (e.g., "Default", "Short", "Detailed", "Emoji"), by default "Default".

    Returns
    -------
    list of dict
        A list of chat message dictionaries including system and user messages.
    """
    return [
        {"role": "system", "content": SYSTEM_PROMPTS[variant] + f"\n\n Today's date is {datetime.now()}"},
        {"role": "user", "content": user_question}
    ]
