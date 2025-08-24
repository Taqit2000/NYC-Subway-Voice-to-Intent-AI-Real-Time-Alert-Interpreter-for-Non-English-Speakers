import os, tempfile
import streamlit as st
from transcribe import transcribe
from parse_intent import parse_transcript

st.set_page_config(page_title="Subway Voice → Intent (MVP)", page_icon="🚇")

st.title("🚇 NYC Subway Voice → Intent (MVP)")
st.write("Upload a subway announcement audio file to transcribe and parse it into a structured alert.")

model = st.selectbox("Whisper model size", ["tiny","base","small","medium"], index=1)
uploaded = st.file_uploader("Audio file", type=["wav","mp3","m4a","mp4","aac","flac","ogg"])

if uploaded is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded.name)[1]) as tmp:
        tmp.write(uploaded.read())
        tmp_path = tmp.name

    with st.spinner("Transcribing with Whisper..."):
        text = transcribe(tmp_path, model)

    st.subheader("Transcript")
    st.write(text)

    st.subheader("Structured alert")
    result = parse_transcript(text)
    st.json(result)

    # clean up temp file
    try:
        os.unlink(tmp_path)
    except Exception:
        pass

st.caption("Tip: For best results, use the mic close to the speaker or a clear recording. This MVP uses a simple rule-based parser you can iterate on.")
