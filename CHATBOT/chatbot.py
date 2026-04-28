import streamlit as st
from google import genai

# --- Config ---
API_KEY = "AIzaSyCb_jBkUfe8j59G84TvuDrPWf1dXmQ7uuI"  # Replace with your key
KB_FILE = "movie_database.txt"

# --- Load KB and init chat (once per session) ---
if "chat" not in st.session_state:
    with open(KB_FILE, "r") as f:
        kb = f.read()

    prompt = f"""
You are a Movie Information Assistant. Your job is to provide answers 
to questions asked by users about movies.

You should answer them in a polite and helpful way.

If there is any question outside of the kb, say you do not have that 
info, and suggest they search on IMDb or Google.

Only refer to the information given below:

{kb}
"""
    client = genai.Client(api_key=API_KEY)
    st.session_state.chat = client.chats.create(
        model="gemini-2.5-flash",
        config={"system_instruction": prompt}
    )
    st.session_state.messages = []

# --- UI ---
st.title("🎬 Movie Chatbot")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if user_input := st.chat_input("Ask about a movie..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    response = st.session_state.chat.send_message(user_input)
    reply = response.text

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)