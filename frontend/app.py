import streamlit as st
import requests

# FastAPI Backend URL
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="ResuMatch AI - Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Style styling for a modern look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    h1 {
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        color: #6c5ce7;
    }
    .stButton>button {
        background: linear-gradient(135deg, #6c5ce7, #8a2be2);
        color: white;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
        border-radius: 8px;
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(108, 92, 231, 0.4);
    }
    </style>
""", unsafe_allow_html=True)

st.title("ResuMatch AI 📄")
st.subheader("Compare your resume against a job description with deep neural analysis")

# Maintain session state for uploaded files and results
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "resume_id" not in st.session_state:
    st.session_state.resume_id = None
if "match_results" not in st.session_state:
    st.session_state.match_results = None

# Sidebar details   
with st.sidebar:
    st.header("Step 1: Upload Resume")
    uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
    
    if uploaded_file:
        if st.button("Analyze & Upload"):
            # Send file to FastAPI
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
            
            with st.spinner("Uploading and indexing resume..."):
                try:
                    # Pass existing user_id as query param to reuse the same user across uploads
                    params = {}
                    if st.session_state.user_id:
                        params["user_id"] = st.session_state.user_id

                    response = requests.post(f"{BACKEND_URL}/upload", files=files, params=params)
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state.user_id = data["user_id"]
                        st.session_state.resume_id = data["resume_id"]
                        st.success(f"Uploaded successfully! Resume ID: {st.session_state.resume_id}")
                    else:
                        st.error(f"Error: {response.json().get('detail', 'Failed to upload')}")
                except Exception as e:
                    st.error(f"Could not connect to FastAPI server: {e}")

# Main screen matching
if st.session_state.resume_id:
    st.header("Step 2: Paste Job Description")
    job_desc = st.text_area("Paste the requirements or job description you are matching against", height=250)
    
    if st.button("Match Job Profile"):
        if not job_desc.strip():
            st.warning("Please paste a valid job description.")
        else:
            with st.spinner("Analyzing resume fit against job description..."):
                try:
                    payload = {"job_description": job_desc}
                    resume_id = st.session_state.resume_id
                    response = requests.post(f"{BACKEND_URL}/resumes/{resume_id}/match", json=payload)
                    
                    if response.status_code == 200:
                        st.session_state.match_results = response.json()["match"]
                        st.success("Analysis complete!")
                    else:
                        st.error(f"Error: {response.json().get('detail', 'Matching failed')}")
                except Exception as e:
                    st.error(f"Error connecting to backend: {e}")

# Step 3: Display match results dashboard
if st.session_state.match_results:
    results = st.session_state.match_results
    st.markdown("---")
    st.header("Analysis Dashboard 📊")
    
    # 1. Scores Metrics
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Overall Match Score", value=f"{results['match_score']}%")
    with col2:
        st.metric(label="Estimated ATS Compatibility Score", value=f"{results['ats_score']}%")
        
    # 2. Skills lists
    st.markdown("### Skill Gaps Analysis")
    skills_col1, skills_col2 = st.columns(2)
    with skills_col1:
        st.subheader("✅ Matched Skills")
        if results.get("matched_skills"):
            for skill in results["matched_skills"]:
                st.markdown(f"- **{skill}**")
        else:
            st.info("No matching skills identified.")
            
    with skills_col2:
        st.subheader("❌ Missing Skills")
        if results.get("missing_skills"):
            for skill in results["missing_skills"]:
                st.markdown(f"- <span style='color:#ff4b4b'>**{skill}**</span>", unsafe_allow_html=True)
        else:
            st.success("No missing skills identified! Perfect alignment.")

    # 3. Strengths and Weaknesses
    st.markdown("### Profile Critique")
    critique_col1, critique_col2 = st.columns(2)
    with critique_col1:
        st.subheader("⭐ Strengths")
        if results.get("strengths"):
            for strength in results["strengths"]:
                st.write(f"✓ {strength}")
        else:
            st.write("None identified.")
            
    with critique_col2:
        st.subheader("⚠️ Gaps / Weaknesses")
        if results.get("weaknesses"):
            for gap in results["weaknesses"]:
                st.write(f"⚠ {gap}")
        else:
            st.write("None identified.")

    # 4. Strategic Feedback
    st.markdown("### 💡 Strategic Resume Feedback")
    st.info(results.get("feedback", "No feedback provided."))