import streamlit as st
from deep_translator import GoogleTranslator

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="🌍 Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translator")
st.write("Translate text between different languages.")

# -----------------------------
# Session State
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "source_lang" not in st.session_state:
    st.session_state.source_lang = "English"

if "target_lang" not in st.session_state:
    st.session_state.target_lang = "Arabic"

# -----------------------------
# Supported Languages
# -----------------------------
languages = {
    "English": "en",
    "Arabic": "ar",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Hindi": "hi",
    "Turkish": "tr",
    "Dutch": "nl",
    "Greek": "el",
    "Chinese": "zh-CN"
}

language_names = list(languages.keys())

# -----------------------------
# User Input
# -----------------------------
text = st.text_area(
    "Enter text:",
    height=150,
    placeholder="Type your text here..."
)

st.caption(f"Characters: {len(text)}")

# -----------------------------
# Language Selection
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.selectbox(
        "Source Language",
        language_names,
        key="source_lang"
    )

with col2:
    st.selectbox(
        "Target Language",
        language_names,
        key="target_lang"
    )


# -----------------------------
# Translate Button
# -----------------------------
if st.button("🌍 Translate", use_container_width=True):

    if text.strip() == "":
        st.warning("⚠️ Please enter text to translate.")

    elif st.session_state.source_lang == st.session_state.target_lang:
        st.warning("⚠️ Please choose different source and target languages.")

    else:

        try:

            with st.spinner("Translating..."):

                translated = GoogleTranslator(
                    source=languages[st.session_state.source_lang],
                    target=languages[st.session_state.target_lang]
                ).translate(text)

            st.success("✅ Translation completed successfully!")

            st.subheader("Translated Text")

            st.text_area(
                "",
                translated,
                height=180
            )

            # -----------------------------
            # Copy
            # -----------------------------
            st.code(translated, language=None)
            st.caption("📋 Click the Copy icon in the top-right corner.")

            # -----------------------------
            # Download Button
            # -----------------------------
            st.download_button(
                label="📥 Download Translation",
                data=translated,
                file_name="translation.txt",
                mime="text/plain",
                use_container_width=True
            )

            # -----------------------------
            # Save Translation History
            # -----------------------------
            st.session_state.history.insert(
                0,
                {
                    "from": st.session_state.source_lang,
                    "to": st.session_state.target_lang,
                    "source_text": text,
                    "translated_text": translated
                }
            )

        except Exception as e:

            st.error(f"❌ Translation Error:\n\n{e}")

# -----------------------------
# Translation History
# -----------------------------
if st.session_state.history:

    st.divider()

    st.subheader("📜 Translation History")

    for i, item in enumerate(st.session_state.history[:5], start=1):

        with st.expander(
            f"{i}. {item['from']} ➜ {item['to']}"
        ):

            st.markdown("**Source Text:**")
            st.write(item["source_text"])

            st.markdown("**Translated Text:**")
            st.write(item["translated_text"])

    # -----------------------------
    # Clear History
    # -----------------------------
    if st.button(
        " Clear History",
        use_container_width=True
    ):
        st.session_state.history = []
        st.rerun()

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption("🌍 CodeAlpha - Language Translator Project")                