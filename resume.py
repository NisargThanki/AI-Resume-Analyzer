import streamlit as st
from config import MODEL_NAME
from utils import extract_text_from_pdf, preprocess_text, clean_model_output_to_json
from analyzer import analyze_resume, analyze_resume_with_jd

# =========================
# STREAMLIT PAGE CONFIG
# =========================
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI Resume Analyzer (ATS Semantic Review)")
st.caption("Upload a resume PDF and get ATS-style feedback, score, and improved bullet points.")

# =========================
# OPTIONAL JOB DESCRIPTION
# =========================
with st.expander("Optional: Paste a Job Description for better alignment feedback"):
    job_description = st.text_area("Job Description", height=180, placeholder="Paste the target job description here...")

# =========================
# UI
# =========================
uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_file:
    try:
        raw_text = extract_text_from_pdf(uploaded_file)
        clean_text = preprocess_text(raw_text)

        st.subheader("Extracted Resume Text")
        st.text_area("Preview", clean_text, height=250)

        col1, col2 = st.columns([1, 1])
        with col1:
            st.info(f"Using model: {MODEL_NAME}")
        with col2:
            st.info("Provider: Groq (OpenAI-compatible API)")

        if st.button("Analyze Resume", use_container_width=True):
            with st.spinner("Analyzing resume..."):
                if job_description and job_description.strip():
                    raw_result = analyze_resume_with_jd(clean_text, job_description.strip())
                else:
                    raw_result = analyze_resume(clean_text)

            try:
                result_json = clean_model_output_to_json(raw_result)

                # Scores
                st.subheader("📊 Scores")
                score_cols = st.columns(2)

                with score_cols[0]:
                    st.metric("ATS Score", result_json.get("overall_score", "N/A"))

                with score_cols[1]:
                    if "jd_match_score" in result_json:
                        st.metric("JD Match Score", result_json.get("jd_match_score", "N/A"))
                    else:
                        st.metric("JD Match Score", "N/A")

                # Summary
                if result_json.get("summary"):
                    st.subheader("🧠 Summary")
                    st.write(result_json["summary"])

                # Section feedback
                st.subheader("📂 Section Feedback")
                section_feedback = result_json.get("section_feedback", {})
                if section_feedback:
                    for section, feedback in section_feedback.items():
                        st.markdown(f"**{section}**")
                        st.write(feedback)
                else:
                    st.write("No section feedback returned.")

                # Missing elements
                missing_elements = result_json.get("missing_elements", [])
                if missing_elements:
                    st.subheader("⚠️ Missing Elements")
                    for item in missing_elements:
                        st.markdown(f"- {item}")

                # JD gaps
                jd_gaps = result_json.get("jd_gaps", [])
                if jd_gaps:
                    st.subheader("🎯 Job Description Gaps")
                    for item in jd_gaps:
                        st.markdown(f"- {item}")

                # Improvement areas
                improvement_areas = result_json.get("improvement_areas", [])
                if improvement_areas:
                    st.subheader("💡 Improvement Areas")
                    for item in improvement_areas:
                        st.markdown(f"- {item}")

                # Contradictions
                contradictions = result_json.get("contradictions", [])
                if contradictions:
                    st.subheader("❌ Contradictions")
                    for item in contradictions:
                        st.markdown(f"- {item}")

                # Improved bullets
                weak_bullets = result_json.get("weak_bullets", [])
                st.subheader("🔧 Improved Bullet Points")
                if weak_bullets:
                    for bullet in weak_bullets:
                        original = bullet.get("original", "")
                        improved = bullet.get("improved", "")
                        st.markdown(f"**Original**")
                        st.error(original if original else "No original bullet provided.")
                        st.markdown(f"**Improved**")
                        st.success(improved if improved else "No improved bullet provided.")
                        st.divider()
                else:
                    st.write("No weak bullet suggestions returned.")

                # Raw JSON expanders were removed as requested.

            except Exception as parse_err:
                st.error(f"Failed to parse model output: {parse_err}")

    except Exception as e:
        st.error(str(e))
else:
    st.markdown(
        """
### How to use
1. Upload a PDF resume.
2. (Optional) Paste a job description.
3. Click **Analyze Resume**.
"""
    )