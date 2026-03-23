import streamlit as st
from memory import get_user_memory, add_memory
from prompts import build_prompt
from llm import get_response


st.title("Customer Support Bot 🤖")

# user id input
user_id = st.text_input("Enter User ID")

# store chat history in session
if "messages" not in st.session_state:
    st.session_state.messages = []

# user question input
question = st.text_input("Ask your question")

if st.button("Send"):

    if user_id and question:

        past_memory = get_user_memory(user_id)

        prompt = build_prompt(past_memory, question)

        answer = get_response(prompt)

        # store memory
        add_memory(user_id, question, answer)

        # display chat
        st.session_state.messages.append(("You", question))
        st.session_state.messages.append(("Bot", answer))


# show conversation
for sender, msg in st.session_state.messages:
    st.write(f"**{sender}:** {msg}")