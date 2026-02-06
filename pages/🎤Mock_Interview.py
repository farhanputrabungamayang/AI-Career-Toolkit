import streamlit as st
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted
import time

st.set_page_config(page_title="Mock Interview", layout="wide")

with st.sidebar:
    if st.button("🏠 Kembali ke Home"):
        st.switch_page("home.py")
    st.divider()

st.title("🎤 AI Mock Interviewer")
st.caption("Latihan interview kerja bareng AI (Auto-Retry Enabled).")

if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
else:
    st.error("API Key belum disetting!")
    st.stop()

with st.sidebar:
    st.header("⚙️ Setup")
    job_role = st.text_input("Posisi:", "Junior Python Developer")
    cv_text = st.text_area("Skill:", "Python, Streamlit, SQL.")
    if st.button("Mulai Baru"):
        st.session_state.messages = []
        st.session_state.interview_active = True
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- FUNGSI AUTO RETRY ---
def get_ai_response(prompt_text):
    max_retries = 3
    target_model = 'gemini-flash-latest' 
    
    for attempt in range(max_retries):
        try:
            model = genai.GenerativeModel(target_model) 
            response = model.generate_content(prompt_text)
            return response.text
        except ResourceExhausted:
            time.sleep(5)
            if attempt == max_retries - 1:
                return "🚦 Server sibuk (Limit Kuota). Tunggu 1 menit ya."
        except Exception as e:
            return f"Error: {e}"

if len(st.session_state.messages) == 0:
    intro_prompt = f"Kamu HRD. Posisi: {job_role}. Kandidat: {cv_text}. Sapa dan ajukan 1 pertanyaan."
    with st.spinner("HRD bersiap..."):
        ai_reply = get_ai_response(intro_prompt)
        st.session_state.messages.append({"role": "assistant", "content": ai_reply})
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_answer := st.chat_input("Jawab..."):
    with st.chat_message("user"):
        st.markdown(user_answer)
    st.session_state.messages.append({"role": "user", "content": user_answer})

    with st.chat_message("assistant"):
        with st.spinner("Menilai..."):
            history = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages[-4:]])
            prompt = f"Posisi: {job_role}. History: {history}. Tugas: Feedback (1-100) & Pertanyaan Baru."
            ai_reply = get_ai_response(prompt)
            st.markdown(ai_reply)
            st.session_state.messages.append({"role": "assistant", "content": ai_reply})