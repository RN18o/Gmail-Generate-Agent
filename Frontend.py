import streamlit as st
from Backend import generate_email

st.set_page_config(page_title="Email Generator", page_icon="📧")

st.title("📧 AI Email Generator")

st.write("Example: *Write an offer letter email for an AI Engineer to Rohit Sharma with package of 25 LPA at Microsoft. HR name is Anjali.*")


if st.button("Clear Chat"):
    st.session_state["messages"] = []

if "messages" not in st.session_state:
    st.session_state["messages"] = []


tone = st.selectbox(
    "Select Tone:",
    ["Professional", "Friendly", "Formal", "Casual", "Corporate"],
)

user_query = st.chat_input("Enter email request...")

if user_query:
    st.chat_message("user").markdown(f"**({tone})**  {user_query}")
    st.session_state["messages"].append({"role": "user", "content": user_query})

    with st.spinner(" Writing email..."):
        response = generate_email(f"{user_query}. Tone: {tone}")

    st.chat_message("assistant").markdown(response)
    st.session_state["messages"].append({"role": "assistant", "content": response})

    st.download_button(
        label=" Download Email",
        data=response,
        file_name="generated_email.txt",
        mime="text/plain"
    )
