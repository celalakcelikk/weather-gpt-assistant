import os
import requests

def get_today_weather(location: str, unit: str = "celsius") -> dict:
    """
    Fetches current weather data for a given location using the WeatherAPI.

    Parameters
    ----------
    location : str
        The name of the location (e.g., "Istanbul, Turkey").
    unit : str, optional
        The unit of temperature to return ("celsius" or "fahrenheit"), by default "celsius".

    Returns
    -------
    dict
        A dictionary containing temperature, condition, wind speed, humidity, and feels-like temperature.
        Returns an error message if the API call fails or returns an error.
    """
    api_key = os.getenv("WEATHER_API_KEY")
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={location}&aqi=no"

    response = requests.get(url)
    data = response.json()
    
    if "error" in data:
        return {"error": data["error"]["message"]}

    return {
        "location": location,
        "temperature": data["current"]["temp_c"] if unit == "celsius" else data["current"]["temp_f"],
        "unit": unit,
        "condition": data["current"]["condition"]["text"],
        "wind_kph": data["current"]["wind_kph"],
        "humidity": data["current"]["humidity"],
        "feelslike_c": data["current"]["feelslike_c"],
    }

def get_forecast_weather(location: str, days: int = 3):
    """
    Fetches forecast weather data for a given location and number of days using the WeatherAPI.

    Parameters
    ----------
    location : str
        The name of the location (e.g., "Istanbul, Turkey").
    days : int, optional
        Number of forecast days to fetch (maximum allowed by API is 10), by default 3.

    Returns
    -------
    dict
        A dictionary containing a list of forecast data (date, average/max/min temperature, condition, rain chance).
        Returns an error message if the API call fails or returns an error.
    """
    api_key = os.getenv("WEATHER_API_KEY")
    url = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={location}&days={days}&aqi=no&alerts=no"
    response = requests.get(url)
    data = response.json()

    if "error" in data:
        return {"error": data["error"]["message"]}

    forecast_days = []
    for day in data["forecast"]["forecastday"]:
        forecast_days.append({
            "date": day["date"],
            "avg_temp_c": day["day"]["avgtemp_c"],
            "condition": day["day"]["condition"]["text"],
            "max_temp_c": day["day"]["maxtemp_c"],
            "min_temp_c": day["day"]["mintemp_c"],
            "chance_of_rain": day["day"]["daily_chance_of_rain"]
        })

    return {
        "location": location,
        "unit": "celsius",
        "forecast_days": forecast_days
    }