import re

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


st.title("Smart PDF search", icon=":material/manage_search:")
st.caption("Find the most relevant passages across every uploaded PDF and text note.")

notes = st.session_state.notes
if not notes:
    st.info("Upload PDF or text notes before searching.")
    st.stop()

pdf_names = [note["name"] for note in notes]
filter_names = st.pills(
    "Filter documents",
    ["All documents"] + pdf_names,
    selection_mode="multi",
    default=["All documents"],
    key="pdf_search_filters",
)

selected_names = None
if "All documents" not in (filter_names or []):
    selected_names = set(filter_names or [])

query = st.text_input(
    "Search your documents",
    placeholder="Example: photosynthesis process",
    key="smart_pdf_search",
)

result_count = st.segmented_control(
    "Results",
    [5, 10, 20],
    default=5,
    key="pdf_search_result_count",
)

if not query.strip():
    st.caption("Type a topic, phrase, or question to search.")
    st.stop()

query_terms = set(re.findall(r"[a-zA-Z]+", query.lower()))
passages = []
for note in notes:
    if selected_names is not None and note["name"] not in selected_names:
        continue

    chunks = re.split(r"\n\s*\n|(?<=[.!?])\s+", note["text"])
    for chunk_number, chunk in enumerate(chunks, start=1):
        chunk = re.sub(r"\s+", " ", chunk).strip()
        if len(chunk.split()) >= 4:
            passages.append(
                {
                    "document": note["name"],
                    "chunk": chunk_number,
                    "text": chunk,
                }
            )

if not passages:
    st.warning("The selected documents do not contain searchable text.")
    st.stop()

corpus = [passage["text"] for passage in passages]
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    sublinear_tf=True,
)
matrix = vectorizer.fit_transform(corpus + [query])
scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()

ranked = []
for passage, score in zip(passages, scores):
    chunk_terms = set(re.findall(r"[a-zA-Z]+", passage["text"].lower()))
    exact_hits = len(query_terms & chunk_terms)
    ranked.append((float(score) + exact_hits * 0.08, passage))

ranked.sort(key=lambda item: item[0], reverse=True)
ranked = [item for item in ranked if item[0] > 0][:result_count]

if not ranked:
    st.warning("No close matches found. Try broader or different keywords.")
    st.stop()

st.subheader(f"{len(ranked)} relevant passages")
result_colors = ["cyan", "violet", "coral"]
for rank, (score, passage) in enumerate(ranked, start=1):
    escaped = passage["text"]
    for term in sorted(query_terms, key=len, reverse=True):
        if len(term) >= 3:
            escaped = re.sub(
                f"(?i)({re.escape(term)})",
                r":violet[\1]",
                escaped,
                count=2,
            )

    color = result_colors[(rank - 1) % len(result_colors)]
    with st.container(
        border=True,
        key=f"pdf-result-{color}-{rank}",
    ):
        top_left, top_right = st.columns([4, 1])
        with top_left:
            st.markdown(f"**Result {rank} — {passage['document']}**")
        with top_right:
            relevance = min(100, max(1, round(score * 100)))
            st.caption(f"{relevance}% match")
        st.write(escaped[:900])
