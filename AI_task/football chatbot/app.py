import streamlit as st
from chatbot import get_response 

st.set_page_config(page_title="Jallo FC Chatbot", page_icon=r"C:\Users\APPLE\Desktop\football chatbot\WhatsApp Image 2025-12-04 at 01.09.01_2979abdd.jpg")

col1, col2 = st.columns([1, 6])  
with col1:
    st.image(r"C:\Users\APPLE\Desktop\football chatbot\WhatsApp Image 2025-12-04 at 01.09.01_2979abdd.jpg", width=120)
with col2:
    st.markdown("""
    <h1 style='display:inline; vertical-align:middle; line-height:110px;'>
        Jallo FC Chatbot 🤖⚽
    </h1>
    """, unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your question here:")
    submit_button = st.form_submit_button(label="🔽")

if submit_button and user_input:
    bot_response = get_response(user_input)
    st.markdown(f"**You:** {user_input}")
    st.markdown(f"**Bot:** {bot_response}")
    st.markdown("---")
    st.session_state.history.append({"user": user_input, "bot": bot_response})

for chat in st.session_state.history[:-1]:
    st.markdown(f"**You:** {chat['user']}")
    st.markdown(f"**Bot:** {chat['bot']}")
    st.markdown("---")

  




