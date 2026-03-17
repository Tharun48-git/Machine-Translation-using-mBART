import streamlit as st
from translator import translate_text

# Page config
st.set_page_config(page_title="MACHINE TRANSLATION", page_icon="🌍", layout="centered")

# Custom CSS
st.markdown("""
    <style>
    body {
        background-color: #0e1117;
    }
    .stTextArea textarea {
        font-size: 16px;
    }
    .big-title {
        text-align: center;
        font-size: 36px;
        font-weight: bold;
        color: #4CAF50;
    }
    .subtitle {
        text-align: center;
        color: gray;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="big-title">🌍 AI Language Translator</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Powered by mBART + NLP</p>', unsafe_allow_html=True)

# Language options
languages = {
    "English": "en_XX",
    "Hindi": "hi_IN",
    "Telugu": "te_IN",
    "French": "fr_XX",
    "Spanish": "es_XX"
}

# Input box
text = st.text_area("✍️ Enter text to translate", height=150)

# Target language
target_lang = st.selectbox("🎯 Select Target Language", list(languages.keys()))

# Button
if st.button("🚀 Translate Now"):

    if text.strip() == "":
        st.warning("Please enter some text!")
    else:
        with st.spinner("Translating... ⏳"):
            result, detected = translate_text(
                text,
                languages[target_lang]
            )

        # Output section
        st.markdown("### 🔍 Detected Language")
        st.info(detected)

        st.markdown("### 🌐 Translated Text")
        st.success(result)

        st.markdown("---")
        st.caption("✨ Built using Transformers | Streamlit | NLP")