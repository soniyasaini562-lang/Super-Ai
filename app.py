import streamlit as st
from groq import Groq

st.set_page_config(page_title="Super AI", page_icon="🤖")

st.title("🤖 Super AI Assistant")
st.write("Aapka apna personal AI. Koi bhi sawal poochiye!")

API_KEY = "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"
client = Groq(api_key=API_KEY)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Apna sawal yahan likhein..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            try:
                messages = [{"role": "system", "content": "Tone polite, respectful, direct. Always address user as 'Aap'."}]
                for m in st.session_state.messages:
                    messages.append({"role": m["role"], "content": m["content"]})
                
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=messages
                )
                answer = response.choices[0].message.content
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"Error: {e}")
                
