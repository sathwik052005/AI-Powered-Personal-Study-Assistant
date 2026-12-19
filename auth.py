import streamlit as st

from auth_store import (
    PASSWORD_REQUIREMENTS_TEXT,
    DuplicateEmailError,
    authenticate_user,
    register_user,
)


st.title("Welcome to StudyFlow", icon=":material/school:")
st.caption("Create your account or sign in to continue to your study workspace.")

if st.session_state.authenticated:
    col1, col2 = st.columns([3, 1])
    with col1:
        st.info(f"You are already signed in as **{st.session_state.student_name or 'Student'}**.")
    with col2:
        if st.button("Sign out", icon=":material/logout:", width="stretch"):
            st.session_state.authenticated = False
            st.session_state.student_name = ""
            st.rerun()
else:
    with st.container(horizontal=True, horizontal_alignment="center"):
        with st.container(width=520, border=True, key="auth-card"):
            mode = st.segmented_control(
                "Account",
                ["Sign in", "Create account"],
                default="Sign in",
                key="auth_mode",
            )
            with st.form("sign_in", border=False):
                name = ""
                if mode == "Create account":
                    name = st.text_input("Student name", key="auth_name")
                email = st.text_input("Email", key="auth_email")
                password = st.text_input(
                    "Password",
                    type="password",
                    max_chars=128,
                    key="auth_password",
                )
                if mode == "Create account":
                    st.caption(PASSWORD_REQUIREMENTS_TEXT)
                submitted = st.form_submit_button(
                    "Create account" if mode == "Create account" else "Sign in",
                    icon=(
                        ":material/person_add:"
                        if mode == "Create account"
                        else ":material/login:"
                    ),
                    type="primary",
                    width="stretch",
                    key="auth_submit",
                )

            if submitted:
                try:
                    if mode == "Create account":
                        register_user(name, email, password)
                        student_name = name.strip()
                        success_message = "Account created successfully."
                    else:
                        student_name = authenticate_user(email, password)
                        if student_name is None:
                            st.error("Email or password is incorrect.")
                            st.stop()
                        success_message = "Signed in successfully."

                    st.session_state.student_name = student_name
                    st.session_state.authenticated = True
                    st.success(success_message)
                    st.switch_page("app_pages/dashboard.py")
                except DuplicateEmailError as exc:
                    st.error(str(exc))
                except ValueError as exc:
                    st.error(str(exc))
