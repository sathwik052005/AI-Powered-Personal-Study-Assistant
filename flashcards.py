import streamlit as st


st.title("Flashcards", icon=":material/style:")

with st.form("add_flashcard", border=True):
    term = st.text_input("Term")
    definition = st.text_area("Definition", height=100)
    submitted = st.form_submit_button(
        "Add flashcard",
        icon=":material/add:",
        type="primary",
    )
if submitted:
    if term.strip() and definition.strip():
        st.session_state.flashcards.append(
            {"term": term.strip(), "definition": definition.strip()}
        )
        st.success("Flashcard added.")
    else:
        st.error("Add both a term and a definition.")

if st.session_state.flashcards:
    st.subheader("Review")
    color_keys = ["cyan", "violet", "coral"]
    for index, card in enumerate(st.session_state.flashcards):
        color_key = color_keys[index % len(color_keys)]
        with st.container(
            border=True,
            key=f"flashcard-card-{color_key}-{index}",
        ):
            st.markdown(f"**{card['term']}**")
            if st.toggle("Show answer", key=f"flashcard_answer_{index}"):
                st.write(card["definition"])
else:
    st.info("Create your first flashcard.")
