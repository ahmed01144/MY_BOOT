import streamlit as st
import google.generativeai as genai

# حط المفتاح بتاعك هنا بين العلامتين
MY_API_KEY = "AIzaSyBrk7hO-XL-MSTIFk2fRr3ieiK_5cxLRUo"

genai.configure(api_key=MY_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("🤖 Gemini Smart Chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("اسألني أي حاجة..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    try:
        response = model.generate_content(prompt)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
        st.chat_message("assistant").write(response.text)
    except Exception as e:
        st.error(f"حدث خطأ: {e}")