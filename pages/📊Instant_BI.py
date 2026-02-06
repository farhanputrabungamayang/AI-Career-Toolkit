import streamlit as st
import google.generativeai as genai
import pandas as pd
import plotly.express as px
import io # PENTING: Untuk fitur download

st.set_page_config(page_title="Instant BI", layout="wide")

with st.sidebar:
    if st.button("🏠 Kembali ke Home"):
        st.switch_page("home.py")
    st.divider()

st.title("📊 Instant BI Dashboard")
st.caption("Upload CSV -> Chat -> Jadi Grafik!")

if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
else:
    st.error("API Key belum disetting!")
    st.stop()

uploaded_file = st.file_uploader("📂 Upload File CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    with st.expander("👀 Lihat Data Mentah"):
        st.dataframe(df.head())

    col1, col2 = st.columns([3, 1])
    with col1:
        query = st.text_input("🤖 Perintah Visualisasi:", placeholder="Contoh: Buat grafik batang Total Penjualan per Kota")
    with col2:
        st.write("") 
        st.write("") 
        generate_btn = st.button("✨ Buat Grafik", use_container_width=True)

    if generate_btn and query:
        # PENGGUNAAN STATUS EXPANDER
        with st.status("🤖 AI sedang bekerja...", expanded=True) as status:
            try:
                st.write("1️⃣ Membaca struktur data...")
                model = genai.GenerativeModel('gemini-flash-latest')
                
                columns = ", ".join(df.columns)
                prompt = f"""
                Dataset pandas 'df'. Kolom: {columns}
                Tugas: {query}
                ATURAN: Buat kode Python pakai 'plotly.express' as px. Simpan ke variabel 'fig'. JANGAN print/markdown.
                """
                
                st.write("2️⃣ Menulis kode Python...")
                response = model.generate_content(prompt)
                code = response.text.replace("```python", "").replace("```", "").strip()
                
                st.write("3️⃣ Mengeksekusi grafik...")
                local_env = {'df': df, 'px': px}
                exec(code, {}, local_env)
                
                status.update(label="✅ Grafik Siap!", state="complete", expanded=False)
                
                if 'fig' in local_env:
                    # Tampilkan Grafik
                    st.plotly_chart(local_env['fig'], use_container_width=True)
                    
                    # FITUR DOWNLOAD HTML
                    buffer = io.StringIO()
                    local_env['fig'].write_html(buffer, include_plotlyjs='cdn')
                    html_bytes = buffer.getvalue().encode()

                    st.download_button(
                        label="💾 Download Grafik (HTML)",
                        data=html_bytes,
                        file_name="grafik_analisa.html",
                        mime="text/html",
                    )
                    
                    with st.expander("💻 Lihat Kode Python"):
                        st.code(code, language='python')
                else:
                    st.error("AI gagal membuat variabel 'fig'.")
                    
            except Exception as e:
                status.update(label="❌ Gagal", state="error")
                st.error(f"Gagal: {e}")

elif uploaded_file is None:
    st.info("👈 Silakan upload file CSV di atas.")