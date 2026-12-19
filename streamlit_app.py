from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="StudyFlow",
    page_icon=":material/school:",
    layout="wide",
)

style_path = Path(__file__).parent / "app_styles.css"
st.html(f"<style>{style_path.read_text(encoding='utf-8')}</style>")

for key, value in {
    "authenticated": False,
    "student_name": "",
    "notes": [],
    "chat_messages": [],
    "flashcards": [],
    "quiz_history": [],
    "study_tasks": [],
}.items():
    st.session_state.setdefault(key, value)

pages = {
    "Welcome": [
        st.Page(
            "app_pages/auth.py",
            title="Sign in",
            icon=":material/person:",
            url_path="signin",
            default=True,
            help="Sign in to your personal study workspace.",
        )
    ],
    "Study": [
        st.Page(
            "app_pages/dashboard.py",
            title="Dashboard",
            icon=":material/dashboard:",
            help="Review study progress, upcoming tasks, and recent activity.",
        ),
        st.Page(
            "app_pages/notes.py",
            title="Upload notes",
            icon=":material/upload_file:",
            help="Upload PDF or text notes and extract them for study tools.",
        ),
        st.Page(
            "app_pages/summarizer.py",
            title="AI summarizer",
            icon=":material/summarize:",
            help="Create a concise summary and key takeaways from your notes.",
        ),
        st.Page(
            "app_pages/pdf_search.py",
            title="Smart PDF search",
            icon=":material/manage_search:",
            help="Search across uploaded PDFs and jump to the most relevant passages.",
        ),
        st.Page(
            "app_pages/chatbot.py",
            title="Study chat",
            icon=":material/chat:",
            help="Ask questions about your study material.",
        ),
        st.Page(
            "app_pages/quiz.py",
            title="Quiz generator",
            icon=":material/quiz:",
            help="Generate practice questions and track quiz attempts.",
        ),
        st.Page(
            "app_pages/flashcards.py",
            title="Flashcards",
            icon=":material/style:",
            help="Create and review flashcards.",
        ),
        st.Page(
            "app_pages/planner.py",
            title="Study planner",
            icon=":material/calendar_month:",
            help="Plan study tasks and organize deadlines.",
        ),
        st.Page(
            "app_pages/speech.py",
            title="Text to speech",
            icon=":material/record_voice_over:",
            help="Listen to selected study text.",
        ),
        st.Page(
            "app_pages/performance.py",
            title="Performance",
            icon=":material/monitoring:",
            help="View quiz and study activity trends.",
        ),
    ],
}

page = st.navigation(pages, position="sidebar")

page_theme = {
    "Sign in": "signin",
    "Dashboard": "dashboard",
    "Upload notes": "notes",
    "AI summarizer": "summarizer",
    "Smart PDF search": "pdf-search",
    "Study chat": "chatbot",
    "Quiz generator": "quiz",
    "Flashcards": "flashcards",
    "Study planner": "planner",
    "Text to speech": "speech",
    "Performance": "performance",
}[page.title]
st.html(f'<div class="studyflow-page-marker studyflow-page-{page_theme}"></div>')

with st.sidebar:
    st.markdown("### StudyFlow")
    st.caption("Your AI-powered study workspace")
    if st.session_state.authenticated:
        st.success(f"Signed in as {st.session_state.student_name or 'Student'}")

if not st.session_state.authenticated and page.title != "Sign in":
    st.switch_page("app_pages/auth.py")

page.run()
