# Weather GPT Assistant

A small Streamlit demo of OpenAI function calling. The model decides when it needs weather data, calls a live weather API through a tool, and turns the result into advice on what to wear and what to do.

![Python](https://img.shields.io/badge/Python-3.11+-3776ab?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-ff4b4b?logo=streamlit&logoColor=white)
![OpenAI function calling](https://img.shields.io/badge/OpenAI-function%20calling-412991)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

![Demo](assets/demo.gif)

## How it works

1. The user's message goes to the chat model with two tool definitions:
   - `get_today_weather(location, unit)`: current conditions
   - `get_forecast_weather(location, days)`: a forecast of 1 to 7 days, 3 by default
2. If the model calls a tool, the app runs it against [WeatherAPI.com](https://www.weatherapi.com/) and sends the result back to the model.
3. The model writes the final answer: what to wear, what to do, and what to watch out for.

The sidebar lets you pick the model and one of four answer styles: Default, Short, Detailed, or Emoji (sectioned, and in the user's language).

## Run it

```bash
git clone https://github.com/celalakcelikk/weather-gpt-assistant.git
cd weather-gpt-assistant
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add OPENAI_API_KEY and WEATHER_API_KEY
streamlit run app.py
```

Logging is configured with environment variables (`LOG_LEVEL`, `LOG_FILE`, `LOG_MAX_BYTES`, `LOG_BACKUPS`). `scripts/quality.sh` runs ruff, black, pylint and pytest.

## Project layout

```
app.py                          Streamlit UI and chat loop
src/services/gpt_call.py        model call, tool dispatch, follow-up call
src/services/tools/weather.py   WeatherAPI.com current and forecast calls
src/utils/                      prompts and tool schemas, constants, logging
```

## License

MIT
