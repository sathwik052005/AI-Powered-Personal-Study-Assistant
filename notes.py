import streamlit as st


def extract_pdf(file) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        return "Install pypdf to extract text from PDF files."

    reader = PdfReader(file)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


st.title("PDF and notes upload", icon=":material/upload_file:")
st.caption("Add source material for summaries, quizzes, flashcards, and chat.")

uploaded = st.file_uploader(
    "Upload a PDF or text file",
    type=["pdf", "txt", "md"],
    accept_multiple_files=True,
    key="notes_upload",
)

if uploaded:
    for file in uploaded:
        if file.name not in [note["name"] for note in st.session_state.notes]:
            if file.name.lower().endswith(".pdf"):
                text = extract_pdf(file)
            else:
                text = file.getvalue().decode("utf-8", errors="replace")
            st.session_state.notes.append({"name": file.name, "text": text})
    st.success(f"{len(uploaded)} file(s) processed.")

if st.session_state.notes:
    st.subheader("Your study library")
    card_colors = ["cyan", "violet", "coral"]
    for index, note in enumerate(st.session_state.notes):
        color = card_colors[index % len(card_colors)]
        with st.container(key=f"note-card-{color}-{index}"):
            with st.expander(note["name"], icon=":material/description:"):
                preview = note["text"].strip()[:4000]
                st.text_area(
                    "Extracted text",
                    value=preview,
                    height=180,
                    key=f"note_preview_{index}",
                    disabled=True,
                )
                if st.button("Remove", key=f"remove_note_{index}", icon=":material/delete:"):
                    st.session_state.notes.pop(index)
                    st.rerun()
else:
    st.info("Upload a file to begin.")
