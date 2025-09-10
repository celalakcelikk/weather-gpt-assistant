"""
Streamlit application for a GPT-powered Weather Assistant.

This app allows users to chat with a weather assistant that uses real-time weather data
to provide outfit suggestions, activity recommendations, and safety tips. Users can configure
assistant behavior using different prompt variants and models.
"""
import os
from dotenv import load_dotenv
load_dotenv()
from src.services.gpt_call import get_gpt_suggestion_with_tools
from src.utils.prompts import create_prompt_structure, SYSTEM_PROMPTS
import streamlit as st
from src.utils.constants import (CHAT_FIRST_MESSAGE, USER_MESSAGE_SAVE_FORMAT, 
                                 CHATBOT_MESSAGE_SAVE_FORMAT, MODELS)
from src.utils.formatter import escape_html
from src.utils.logging import configure_logging, get_logger
configure_logging()
logger = get_logger(__name__)

st.set_page_config(page_title="🌤️ Weather Assistant GPT", layout="centered")

st.title("🌤️ Weather Assistant GPT")

# Sidebar with settings: model selection, assistant variant, and conversation clearing
with st.sidebar:
    st.header("⚙️ Settings")

    st.subheader("Model")
    model_name = st.selectbox(
        "OpenAI Model",
        MODELS,
        index=0
    )
    st.subheader("Variant")
    prompt_variant = st.selectbox(
    "Select assistant personality:",
    options=list(SYSTEM_PROMPTS.keys()),
    index=0
    )
    st.subheader("Actions")
    if st.button("🧹 Clear Conversation"):
        st.session_state.clear()
        st.rerun()

    st.markdown("---")
    st.caption("Theme: Using Streamlit system theme")


# Initialize chat message history on first run or after reset
if "messages" not in st.session_state:
    st.session_state.messages = CHAT_FIRST_MESSAGE.copy()

# Render chat messages from session state
chat_box = st.container()
with chat_box:
    for m in st.session_state.messages:
        if m["role"] == "user":
            safe = escape_html(m["content"])
            with st.chat_message("user"):
                st.markdown(m["content"])
        else:
            with st.chat_message("assistant"):
                st.markdown(m["content"])
                meta = m.get("meta")
                if meta:
                    st.markdown(
                        f"<div style='opacity: 0.6; font-size: 0.85rem; font-style: italic;color:green'>{meta}</div>",
                        unsafe_allow_html=True,
                    )

# Input box for user messages
user_msg = st.chat_input("Type a message (press Enter to send)…")

# Process user input, generate prompt, call GPT function, and display response
if user_msg and user_msg.strip():
    logger.info(f"The Model Name is '{model_name}' and Prompt Variant is '{prompt_variant}'")
    user_message_prompt = USER_MESSAGE_SAVE_FORMAT.copy()
    user_message_prompt["content"] = user_msg
    st.session_state.messages.append(user_message_prompt)
    
    with st.chat_message("user"):
        st.markdown(user_msg)
        
    with st.spinner("Thinking..."):
        message_list = create_prompt_structure(user_question=user_msg, variant=prompt_variant)
        chatbot_answer = get_gpt_suggestion_with_tools(message_list=message_list, model_name=model_name)
        print(chatbot_answer)
        with st.chat_message("assistant"):
            params_info = f"Model: `{model_name}` · Prompt Variant: {prompt_variant} "
            chatbot_message_prompt = CHATBOT_MESSAGE_SAVE_FORMAT.copy()
            chatbot_message_prompt["content"] = chatbot_answer
            chatbot_message_prompt["meta"] = params_info
            print(chatbot_message_prompt)
            st.session_state.messages.append(chatbot_message_prompt)
            logger.info(f"Prompt of Chatbot Message is '{chatbot_message_prompt}'")
            st.markdown(chatbot_answer)
            
            st.markdown(
            f"<div style='opacity: 0.6; font-size: 0.85rem; font-style: italic;color:green'>{params_info}</div>",
            unsafe_allow_html=True)

    st.rerun()