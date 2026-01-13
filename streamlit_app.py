import streamlit as st
import requests
import json

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(page_title="Resume Agent", layout="wide")

st.title("🧠 Resume Optimization Agent")
st.caption("Human-in-the-Loop AI using Ollama")

# Session state
if "resume_id" not in st.session_state:
    st.session_state.resume_id = None

if "jd_analysis" not in st.session_state:
    st.session_state.jd_analysis = ""

if "optimized_resume" not in st.session_state:
    st.session_state.optimized_resume = ""

if "match_score" not in st.session_state:
    st.session_state.match_score = None


# --- Input Section ---
st.header("1️⃣ Input")

job_description = st.text_area(
    "Job Description",
    height=200,
)

resume_text = st.text_area(
    "Resume",
    height=200,
)

# --- Analyze JD ---
if st.button("Analyze JD"):
    if not job_description or not resume_text:
        st.error("Please provide both Job Description and Resume.")
    else:
        with st.spinner("Analyzing Job Description..."):
            res = requests.post(
                f"{API_BASE}/optimize-resume",
                json={
                    "user_id": "sudarshan",
                    "job_description": job_description,
                    "resume_text": resume_text,
                },
                timeout=120,
            )

            data = res.json()
            st.session_state.resume_id = data["resume_id"]
            st.session_state.jd_analysis = json.dumps(
                data["jd_analysis"], indent=2
            )

        st.success("JD analysis completed. Please review and approve.")

# --- Human Approval ---
if st.session_state.resume_id:
    st.header("2️⃣ Review & Approve JD Analysis")

    edited_analysis = st.text_area(
        "JD Analysis (Editable JSON)",
        value=st.session_state.jd_analysis,
        height=300,
    )

    if st.button("Approve & Rewrite Resume"):
        with st.spinner("Rewriting resume..."):
            try:
                edited_json = json.loads(edited_analysis)
            except json.JSONDecodeError:
                st.error("Invalid JSON. Please fix before approving.")
                st.stop()

            res = requests.post(
                f"{API_BASE}/approve/{st.session_state.resume_id}",
                json=edited_json,
                timeout=120,
            )

            data = res.json()
            st.session_state.optimized_resume = data["optimized_resume"]
            st.session_state.match_score = data["match_score"]

        st.success("Resume optimized successfully!")

# --- Output Section ---
if st.session_state.optimized_resume:
    st.header("3️⃣ Output")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Optimized Resume")
        st.text_area(
            "",
            value=st.session_state.optimized_resume,
            height=400,
        )

    with col2:
        st.subheader("Match Score")
        st.metric(
            label="JD Match %",
            value=st.session_state.match_score,
        )
