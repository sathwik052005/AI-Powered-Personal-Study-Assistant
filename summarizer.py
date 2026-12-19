import re

import streamlit as st


def summarize_locally(text: str, sentences: int) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    pieces = re.split(r"(?<=[.!?])\s+", clean)
    pieces = [piece for piece in pieces if len(piece.split()) >= 4]
    if not pieces:
        return "No readable text was found."
    step = max(1, len(pieces) // sentences)
    selected = pieces[::step][:sentences]
    return " ".join(selected)


st.title("AI notes summarizer", icon=":material/summarize:")

source = st.segmented_control(
    "Source",
    ["Uploaded notes", "Paste text"],
    default="Uploaded notes",
    key="summarizer_source",
)
text = ""
if source == "Uploaded notes":
    names = [note["name"] for note in st.session_state.notes]
    if names:
        selected = st.selectbox("Choose a note", names, key="summarizer_note")
        text = next(note["text"] for note in st.session_state.notes if note["name"] == selected)
    else:
        st.info("Upload a note first.")
else:
    text = st.text_area(
        "Text to summarize",
        height=220,
        key="summarizer_pasted_text",
    )

length = st.segmented_control(
    "Summary length",
    ["Short", "Medium", "Detailed"],
    default="Medium",
    key="summary_length",
)
sentence_count = {"Short": 3, "Medium": 6, "Detailed": 10}[length]

if st.button(
    "Create summary",
    type="primary",
    icon=":material/auto_awesome:",
    disabled=not text.strip(),
    key="create_summary",
):
    summary = summarize_locally(text, sentence_count)
    st.session_state.last_summary = summary

if summary := st.session_state.get("last_summary"):
    with st.container(border=True, key="summarizer_result"):
        st.subheader("Summary")
        st.write(summary)
