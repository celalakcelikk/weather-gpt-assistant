import os
import openai
import json
from src.utils.constants import FUNCS_JSON, FUNC_TOOLS
from src.utils.prompts import create_prompt_structure

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_gpt_suggestion_with_tools(message_list: list, model_name: str):
    """
    Handles GPT function calling using OpenAI's ChatCompletion API with optional tool use.

    This function sends a list of messages to the OpenAI API, optionally triggers a tool/function call,
    and handles a follow-up call with the returned tool output. It returns the final GPT message.

    Parameters
    ----------
    message_list : list
        A list of dictionaries representing the chat history. Each message should follow OpenAI's expected format.
    model_name : str
        The name of the OpenAI model to use (e.g., "gpt-4o").

    Returns
    -------
    str
        The final content of the GPT's response. If a tool call is made, it includes the output from the function call.
    """
    
    response = client.chat.completions.create(
            model=model_name,
            messages=message_list,
            tools=FUNC_TOOLS,
            tool_choice="auto"
        )
    
    msg = response.choices[0].message
    
    if msg.tool_calls:
        func_name = msg.tool_calls[0].function.name
        arguments = json.loads(msg.tool_calls[0].function.arguments)
        
        if func_name in FUNCS_JSON.keys():
            weather_data = FUNCS_JSON[func_name](**arguments)
        else:
            return f"Unknown function: {func_name}"
        
        function_prompt = {"role": "function",
                           "name": func_name, 
                           "content": json.dumps(weather_data)}

        final_message_list = message_list.copy()
        final_message_list.append(function_prompt)
        
        final_response = client.chat.completions.create(
            model=model_name,
            messages=final_message_list
        )
        return final_response.choices[0].message.content
    else:
        return msg.content