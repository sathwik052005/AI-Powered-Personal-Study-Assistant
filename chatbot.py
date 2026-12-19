import streamlit as st


st.title("AI study chatbot", icon=":material/chat:")
st.caption("Ask questions about your uploaded notes and keep the conversation going.")

context = "\n\n".join(
    f"### {note['name']}\n{note['text'][:5000]}" for note in st.session_state.notes
)


def render_message(role: str, content: str, index: int) -> None:
    with st.container(key=f"chat_{role}_{index}"):
        with st.chat_message(role):
            st.write(content)


for index, message in enumerate(st.session_state.chat_messages):
    render_message(message["role"], message["content"], index)

prompt = st.chat_input(
    placeholder="Ask a question about your study material",
    key="study_chat_input",
)
if prompt:
    st.session_state.chat_messages.append({"role": "user", "content": prompt})
    render_message("user", prompt, len(st.session_state.chat_messages) - 1)

    if context:
        answer = (
            f"I found material related to your question in your uploaded notes. "
            f"Here is the closest available context:\n\n"
            f"{context[:1800]}"
        )
    else:
        answer = (
            "Upload a PDF or add notes first, then I can answer questions using "
            "your study material."
        )
    st.session_state.chat_messages.append({"role": "assistant", "content": answer})
    render_message("assistant", answer, len(st.session_state.chat_messages) - 1)
