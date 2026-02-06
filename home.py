import streamlit as st
from streamlit_lottie import st_lottie
import requests

# Konfigurasi Halaman
st.set_page_config(
    page_title="AI Career Toolkit",
    page_icon="🚀",
    layout="wide"
)

# --- FUNGSI LOAD ANIMASI ---
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# --- CSS: TEMA PROFESIONAL ---
st.markdown("""
    <style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    .hero-title {
        background: linear-gradient(to right, #FFD700, #FDB931);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5rem;
        font-weight: 800;
        margin-bottom: 0px;
    }
    .hero-subtitle { color: #A0AAB5; font-size: 1.2rem; margin-bottom: 30px; }
    .feature-card {
        background-color: #1E232B; padding: 20px; border-radius: 15px;
        border: 1px solid #2B313E; transition: transform 0.3s ease; height: 200px;
    }
    .feature-card:hover {
        transform: translateY(-5px); border-color: #FFD700;
        box-shadow: 0 10px 20px rgba(0,0,0,0.3);
    }
    section[data-testid="stSidebar"] { background-color: #161B22; }
    </style>
""", unsafe_allow_html=True)

# --- HEADER DENGAN ANIMASI ---
# Load animasi roket/coding dari LottieFiles
lottie_coding = load_lottieurl("https://lottie.host/5aee9359-c29d-473d-b4f0-46a48d88e001/6ay2z0G8Qx.json")

col_anim, col_text = st.columns([1, 2])

with col_anim:
    if lottie_coding:
        st_lottie(lottie_coding, height=250, key="coding")
    else:
        st.image("https://cdn-icons-png.flaticon.com/512/3094/3094396.png", width=150)

with col_text:
    st.markdown('<h1 class="hero-title">AI Career Toolkit</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-subtitle">Platform All-in-One untuk mengakselerasi karir dan produktivitas Anda, ditenagai oleh Google Gemini 2.0.</p>', unsafe_allow_html=True)

st.divider()

# --- MENU NAVIGATION CARDS ---
st.write("### 🛠️ Pilih Tools Anda:")

col1, col2, col3 = st.columns(3)

# Kartu 1
with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>📊 Instant BI</h3>
        <p>Analisa data CSV dan buat visualisasi grafik otomatis dengan perintah teks sederhana.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Buka Dashboard", key="btn1", use_container_width=True):
        st.switch_page("pages/1_📊_Instant_BI.py")

# Kartu 2
with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>♻️ Content Factory</h3>
        <p>Repurpose video Youtube menjadi konten sosial media (Thread, Blog, LinkedIn) instan.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Buka Tools", key="btn2", use_container_width=True):
        st.switch_page("pages/2_♻️_Content_Repurposer.py")

# Kartu 3
with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>🎤 Mock Interview</h3>
        <p>Simulasi wawancara kerja dengan AI HRD. Dapatkan feedback nilai jawaban secara real-time.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Mulai Latihan", key="btn3", use_container_width=True):
        st.switch_page("pages/3_🎤_Mock_Interview.py")

st.markdown("---")
st.info("💡 **Tips:** Gunakan sidebar untuk navigasi cepat antar menu.")