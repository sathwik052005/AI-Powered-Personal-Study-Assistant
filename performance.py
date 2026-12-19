import pandas as pd
import streamlit as st


st.title("Performance tracking", icon=":material/monitoring:")

history = st.session_state.quiz_history
if history:
    data = pd.DataFrame(
        {
            "Attempt": [f"Quiz {i + 1}" for i in range(len(history))],
            "Score": [item["score"] for item in history],
        }
    )
    latest = history[-1]["score"]
    col1, col2, col3 = st.columns(3)
    with col1.container(key="performance-latest-score"):
        st.metric("Latest score", f"{latest}%", border=True)
    with col2.container(key="performance-quiz-count"):
        st.metric("Quizzes taken", len(history), border=True)
    with col3.container(key="performance-average-score"):
        st.metric(
            "Average score",
            f"{sum(item['score'] for item in history) / len(history):.0f}%",
            border=True,
        )
    with st.container(border=True, key="performance-score-chart"):
        st.subheader("Quiz score trend", icon=":material/trending_up:")
        st.echarts_chart(
            {
                "tooltip": {"trigger": "axis", "valueFormatter": "percent"},
                "dataset": {"source": data},
                "xAxis": {"type": "category"},
                "yAxis": {"type": "value", "min": 0, "max": 100},
                "series": [{"type": "line", "encode": {"x": "Attempt", "y": "Score"}}],
            },
            alt="Line chart of quiz scores over attempts",
        )
    with st.container(border=True, key="performance-attempt-history"):
        st.subheader("Attempt history", icon=":material/history:")
        st.dataframe(
            pd.DataFrame(history),
            hide_index=True,
            alt="Table of quiz attempt scores",
        )
else:
    with st.container(border=True, key="performance-empty-state"):
        st.info("Complete a quiz to start tracking performance.")
