import streamlit as st
import os
import google.generativeai as genai
from PyPDF2 import PdfReader

def get_resume_feedback(resume_text, job_description):
    """
    Analyzes the resume against the job description and provides feedback.
    """
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
        genai.configure(api_key=api_key)

        prompt = f"""
        You are an expert career coach and resume writer. Your task is to analyze the provided resume and job description and give actionable advice to tailor the resume for the job.

        **Resume Content:**
        ---
        {resume_text}
        ---

        **Job Description:**
        ---
        {job_description}
        ---

        Please provide your analysis in the following three sections, using Markdown for formatting:

        ### 1. Keyword Alignment
        Compare the keywords and key phrases from the job description with the resume. List the top 5-7 most important keywords from the job description that are missing or underrepresented in the resume. For each keyword, suggest a specific way to incorporate it.

        ### 2. Experience Highlighting
        Based on the job description, which parts of the resume's experience section are most relevant? Suggest how to rephrase or expand on 2-3 bullet points in the resume to better highlight accomplishments and skills that match the job requirements. Provide "before" and "after" examples.

        ### 3. Summary Statement Revision
        Rewrite the resume's summary or objective statement to be a powerful, concise pitch that is highly tailored for this specific job. If no summary exists, create one.
        """

        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        st.error(f"An error occurred: {e}")
        st.error("Please ensure your Google API key is correctly configured in your secrets.")
        return None

# --- Page Configuration ---
st.set_page_config(
    page_title="AI-Powered Resume Tailor",
    page_icon="📄",
    layout="wide"
)

# --- App Title and Description ---
st.title("📄 AI-Powered Resume Tailor")
st.markdown("""
Welcome! This tool helps you tailor your resume to a specific job description using AI. 
**Upload your resume as a PDF** and paste the job description below to get started.
""")

# --- Input Fields ---
st.header("Step 1: Provide Your Details")

col1, col2 = st.columns(2)

with col1:
    resume_pdf = st.file_uploader("📂 Upload Your Resume (PDF)", type="pdf")

with col2:
    job_description_text = st.text_area("🎯 Paste the Job Description Here", height=300, placeholder="Paste the job description you are targeting...")

# --- Analysis Button ---
if st.button("Analyze and Suggest Improvements", type="primary"):
    if resume_pdf is not None and job_description_text:
        with st.spinner("Analyzing your resume against the job description..."):
            # Extract text from PDF
            pdf_reader = PdfReader(resume_pdf)
            resume_text = ""
            for page in pdf_reader.pages:
                resume_text += page.extract_text()

            feedback = get_resume_feedback(resume_text, job_description_text)
            st.header("Step 2: Review Your Tailored Suggestions")
            if feedback:
                st.markdown(feedback)
    else:
        st.warning("Please upload your resume PDF and paste the job description.")