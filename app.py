import streamlit as st
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import whisper
import tempfile

st.set_page_config(
    page_title="Assistente de Decupagem",
    page_icon="🎬",
    layout="wide"
)

# ===== ESTILO =====
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top left, #243b55 0%, #050816 45%, #02040a 100%);
    color: white;
}

.main-title {
    font-size: 48px;
    font-weight: 800;
}

.subtitle {
    color: #b8c2d6;
    margin-bottom: 20px;
}

.card {
    background: rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 25px;
    border: 1px solid rgba(255,255,255,0.15);
}
</style>
""", unsafe_allow_html=True)

# ===== LAYOUT =====
col1, col2 = st.columns([1.4, 1])

with col1:
    st.markdown('<div class="main-title">🎬 Assistente de Decupagem</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Transcreva aulas automaticamente com IA</div>', unsafe_allow_html=True)

    arquivo = st.file_uploader(
        "Envie um áudio ou vídeo",
        type=["mp3", "wav", "mp4", "m4a"]
    )

    if arquivo:
        st.success(f"Arquivo recebido: {arquivo.name}")

        if st.button("Gerar transcrição"):
            with st.spinner("Transcrevendo áudio..."):

                with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
                    tmp_file.write(arquivo.read())
                    caminho_audio = tmp_file.name

                model = whisper.load_model("base")
                resultado = model.transcribe(caminho_audio)

            st.markdown("### 📄 Transcrição")
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.write(resultado["text"])
            st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 🚀 Como funciona")
    st.write("1. Envie o áudio")
    st.write("2. IA transcreve automaticamente")
    st.write("3. Use a transcrição para decupagem")
    st.markdown('</div>', unsafe_allow_html=True)