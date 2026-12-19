import pandas as pd
import streamlit as st


st.title("Student dashboard", icon=":material/dashboard:")
st.caption("A quick overview of your current study momentum.")

quiz_history = st.session_state.quiz_history
completed_tasks = sum(task["done"] for task in st.session_state.study_tasks)
total_tasks = len(st.session_state.study_tasks)
average_score = (
    sum(item["score"] for item in quiz_history) / len(quiz_history)
    if quiz_history
    else 0
)

student_name = st.session_state.student_name or "Student"
with st.container(border=True, key="dashboard-hero"):
    left, right = st.columns([3, 1], vertical_alignment="center")
    with left:
        st.markdown(f"### Welcome back, {student_name}!")
        st.caption("Keep your streak alive. One focused session is all it takes.")
    with right:
        st.metric(
            "Study streak",
            "7 days",
            "+2 this week",
            border=True,
            chart_data=[2, 3, 3, 5, 4, 6, 7],
            chart_type="bar",
        )

metric_cols = st.columns(4)
metric_data = [
    ("notes", "Notes uploaded", len(st.session_state.notes), ":material/upload_file:", "+ Add more"),
    ("tasks", "Tasks complete", completed_tasks, ":material/task_alt:", f"{completed_tasks}/{total_tasks}"),
    ("flashcards", "Flashcards", len(st.session_state.flashcards), ":material/style:", "Ready to review"),
    ("quiz", "Average quiz", f"{average_score:.0f}%", ":material/emoji_events:", "Keep improving"),
]
for col, (key, label, value, icon, detail) in zip(metric_cols, metric_data):
    with col:
        with st.container(
            border=True,
            height="stretch",
            key=f"dashboard-metric-{key}",
        ):
            st.markdown(f"{icon} **{label}**")
            st.metric(
                label,
                value,
                detail,
                label_visibility="collapsed",
                border=True,
            )

left, right = st.columns([2, 1])
with left:
    with st.container(border=True, key="dashboard-activity"):
        st.subheader("Weekly study activity", icon=":material/bar_chart:")
        activity = pd.DataFrame(
            {
                "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
                "Minutes": [35, 50, 25, 65, 45, 80, 40],
            }
        )
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis", "valueFormatter": "%,d min"},
                "dataset": {"source": activity},
                "grid": {"left": 45, "right": 20, "top": 35, "bottom": 30},
                "xAxis": {"type": "category"},
                "yAxis": {"type": "value", "name": "Minutes"},
                "series": [
                    {
                        "type": "bar",
                        "encode": {"x": "Day", "y": "Minutes"},
                        "showBackground": True,
                        "itemStyle": {"borderRadius": [8, 8, 0, 0]},
                    }
                ],
            },
            alt="Study activity chart showing 340 total minutes across the week",
        )

with right:
    with st.container(border=True, key="dashboard-focus"):
        st.subheader("Today's focus", icon=":material/radar:")
        if st.session_state.study_tasks:
            for task in st.session_state.study_tasks[:5]:
                task["done"] = st.checkbox(
                    task["title"],
                    value=task["done"],
                    key=f"dashboard_task_{task['id']}",
                )
        else:
            st.info("No tasks yet.")
            st.caption("Add a task in the study planner.")

st.subheader("Subject progress", icon=":material/insights:")
subject_cols = st.columns(3)
subjects = [
    ("Mathematics", 72, ":material/calculate:"),
    ("Science", 58, ":material/science:"),
    ("Languages", 84, ":material/translate:"),
]
for col, (subject, progress, icon) in zip(subject_cols, subjects):
    with col:
        with st.container(
            border=True,
            height="stretch",
            key=f"dashboard-subject-{subject.lower()}",
        ):
            st.markdown(f"{icon} **{subject}**")
            st.progress(progress / 100, text=f"{progress}% complete")
