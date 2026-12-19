import datetime

import streamlit as st


st.title("Study planner", icon=":material/calendar_month:")

with st.form("study_task", border=True):
    title = st.text_input("Task")
    due = st.date_input("Due date", value=datetime.date.today())
    subject = st.text_input("Subject")
    priority = st.segmented_control("Priority", ["Low", "Medium", "High"])
    submitted = st.form_submit_button(
        "Add task",
        icon=":material/add:",
        type="primary",
    )

if submitted:
    if title.strip():
        st.session_state.study_tasks.append(
            {
                "id": len(st.session_state.study_tasks) + 1,
                "title": title.strip(),
                "subject": subject.strip() or "General",
                "due": due.isoformat(),
                "priority": priority,
                "done": False,
            }
        )
        st.success("Study task scheduled.")
    else:
        st.error("Enter a task name.")

if st.session_state.study_tasks:
    st.subheader("Upcoming tasks")
    priority_colors = {"High": "coral", "Medium": "amber", "Low": "teal"}
    for task in st.session_state.study_tasks:
        color = priority_colors.get(task["priority"], "violet")
        with st.container(
            border=True,
            key=f"planner-task-{color}-{task['id']}",
        ):
            left, right = st.columns([4, 1])
            with left:
                st.markdown(f"**{task['title']}**")
                st.caption(f"{task['subject']} • Due {task['due']} • {task['priority']} priority")
            with right:
                task["done"] = st.checkbox(
                    "Complete",
                    value=task["done"],
                    key=f"planner_task_{task['id']}",
                )
else:
    with st.container(border=True, key="planner-empty-state"):
        st.info("Your study plan is empty.")
