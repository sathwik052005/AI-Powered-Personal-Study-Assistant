# StudyFlow

AI Powered Personal Study Assistant built with Streamlit.

## Run

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
py -3 -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

The app includes sign-in, dashboard, PDF/text notes, summarization, chatbot, quiz,
flashcards, study planning, text-to-speech, and performance tracking. Accounts are
stored in the local, ignored `studyflow.db` SQLite file; duplicate emails are rejected
without hardcoded addresses, and passwords must contain 8-128 characters with
uppercase, lowercase, a number, and a special character. Passwords are stored as
salted PBKDF2 hashes. AI features remain local demos until external AI provider
credentials are configured.

All modules share a colorful CSS treatment for page titles and bordered cards, with
a distinct subtle background tint for each module. Edit `app_styles.css` to adjust
the shared visual style.
