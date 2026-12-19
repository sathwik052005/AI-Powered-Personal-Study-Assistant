import streamlit as st


st.title("Text to speech", icon=":material/record_voice_over:")

text = st.text_area("Text to read", height=220, key="speech_text")
voice = st.segmented_control(
    "Voice style",
    ["Clear", "Slow", "Brief"],
    key="speech_voice_style",
)

if st.button(
    "Read aloud",
    type="primary",
    icon=":material/play_arrow:",
    disabled=not text.strip(),
    key="speech_play_button",
):
    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.say(text[:4000])
        engine.runAndWait()
    except Exception as exc:
        st.error(f"Text-to-speech is unavailable: {exc}")
    else:
        with st.container(key="speech-status"):
            st.success("Finished reading the selected text.")
