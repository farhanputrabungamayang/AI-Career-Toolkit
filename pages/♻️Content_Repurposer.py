import streamlit as st
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

st.set_page_config(page_title="Content Repurposer", layout="wide")

with st.sidebar:
    if st.button("🏠 Kembali ke Home"):
        st.switch_page("home.py")
    st.divider()

st.title("♻️ AI Content Repurposer")
st.caption("Youtube to Social Media Generator.")

if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
else:
    st.error("API Key belum disetting!")
    st.stop()

def get_video_id(url):
    query = urlparse(url)
    if query.hostname == 'youtu.be': return query.path[1:]
    if query.hostname in ('www.youtube.com', 'youtube.com'):
        if query.path == '/watch': return parse_qs(query.query)['v'][0]
        if query.path[:7] == '/embed/': return query.path.split('/')[2]
        if query.path[:3] == '/v/': return query.path.split('/')[2]
    return None

col1, col2 = st.columns([2, 1])
with col1:
    youtube_url = st.text_input("🔗 Link Youtube", placeholder="https://...")
with col2:
    content_type = st.selectbox("Output:", ["Twitter Thread", "LinkedIn Post", "Artikel Blog", "Ringkasan"])

if youtube_url and st.button("🚀 Generate Konten"):
    video_id = get_video_id(youtube_url)
    if not video_id:
        st.error("Link tidak valid!")
    else:
        st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", width=300)
        with st.status("🤖 AI sedang bekerja...", expanded=True) as status:
            try:
                st.write("📥 Mengambil transkrip video...")
                transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['id', 'en'])
                full_text = " ".join([t['text'] for t in transcript_list])
                if len(full_text) > 20000: full_text = full_text[:20000]

                st.write("🧠 Menulis konten...")
                model = genai.GenerativeModel('gemini-flash-latest')
                prompt = f"Role: Social Media Expert. Ubah transkrip ini jadi {content_type}. Transkrip: {full_text}. Bahasa: Indonesia."
                response = model.generate_content(prompt)
                
                status.update(label="✅ Selesai!", state="complete", expanded=False)
                
                st.subheader(f"✨ Hasil {content_type}")
                st.text_area("Copy hasil:", value=response.text, height=400)
                
                # FITUR DOWNLOAD TEXT
                st.download_button(
                    label="💾 Download Hasil (.txt)",
                    data=response.text,
                    file_name=f"konten_{content_type}.txt",
                    mime="text/plain"
                )
                
            except Exception as e:
                status.update(label="❌ Gagal", state="error")
                st.error(f"Error: {e}. (Pastikan video memiliki CC/Subtitle)")