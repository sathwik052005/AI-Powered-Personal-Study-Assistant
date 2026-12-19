import random

import streamlit as st


st.title("AI quiz generator", icon=":material/quiz:")

note_names = [note["name"] for note in st.session_state.notes]
selected_name = st.selectbox(
    "Choose study material",
    ["Paste text"] + note_names,
    key="quiz_material",
)
source_text = st.text_area("Quiz text", height=160, key="quiz_source_text")
if selected_name != "Paste text":
    source_text = next(note["text"] for note in st.session_state.notes if note["name"] == selected_name)

count = st.segmented_control(
    "Number of questions",
    [3, 5, 10],
    key="quiz_question_count",
)

if st.button(
    "Generate quiz",
    type="primary",
    icon=":material/auto_awesome:",
    disabled=not source_text.strip(),
    key="generate_quiz",
):
    words = [word.strip(".,!?;:") for word in source_text.split() if len(word.strip(".,!?;:")) > 7]
    random.shuffle(words)
    quiz = []
    for i in range(count):
        answer = words[i] if i < len(words) else f"Concept {i + 1}"
        distractors = [w for w in words if w != answer][:3]
        while len(distractors) < 3:
            distractors.append(f"Option {len(distractors) + 1}")
        options = distractors + [answer]
        random.shuffle(options)
        quiz.append({"question": f"What key term is associated with the study text? (Question {i + 1})", "answer": answer, "options": options})
    st.session_state.current_quiz = quiz

quiz = st.session_state.get("current_quiz", [])
if quiz:
    with st.form("quiz_form", border=True):
        answers = {}
        for i, item in enumerate(quiz):
            answers[i] = st.radio(
                item["question"],
                item["options"],
                key=f"quiz_answer_{i}",
            )
        submitted = st.form_submit_button("Submit answers", icon=":material/send:")
    if submitted:
        correct = sum(answers[i] == item["answer"] for i, item in enumerate(quiz))
        score = round(correct / len(quiz) * 100)
        st.session_state.quiz_history.append({"score": score, "correct": correct, "total": len(quiz)})
        with st.container(key="quiz-score-result"):
            st.success(f"Your score: {score}% ({correct}/{len(quiz)} correct)")
