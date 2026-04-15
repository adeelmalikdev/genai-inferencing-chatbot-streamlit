import streamlit as st
import google.generativeai as genai
import os


# Configure API
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key = api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("Gemini Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Take user input
prompt = st.chat_input("Ask me anything...")

if prompt:
    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.chat_message("user").write(prompt)

    # Generate response
    response = model.generate_content(prompt)
    reply = response.text

    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.chat_message("assistant").write(reply)