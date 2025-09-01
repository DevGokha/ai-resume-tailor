# 📄 AI-Powered Resume Tailor

An intelligent web application that helps job seekers optimize their resumes for specific job descriptions. This tool leverages the Google Gemini API to provide actionable feedback, ensuring your resume stands out to recruiters.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ai-resume-tailor-createdby-devgokha434.streamlit.app/)



## ✨ Key Features

-   **PDF Resume Analysis:** Directly upload your resume in PDF format for a seamless experience.
-   **Keyword Alignment:** Identifies crucial keywords from the job description that are missing from your resume and suggests how to incorporate them.
-   **Experience Highlighting:** Recommends how to rephrase experience bullet points to better match the target role, providing "before" and "after" examples.
-   **Summary Statement Revision:** Rewrites or creates a powerful summary statement tailored to the job.

## 🛠️ Tech Stack

-   **Frontend:** Streamlit
-   **Language:** Python
-   **PDF Parsing:** PyPDF2
-   **Core AI Model:** Google Gemini API
-   **Deployment:** Streamlit Community Cloud

## 🚀 Live Application

Test the live application here: **[https://ai-resume-tailor-createdby-devgokha434.streamlit.app/]**

## ⚙️ How to Run Locally

To get this project running on your own machine, follow these steps.

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/DevGokha/ai-resume-tailor.git]
    cd ai-resume-tailor
    ```

2.  **Set Up a Virtual Environment:**
    ```bash
    python -m venv venv
    # On macOS/Linux:
    source venv/bin/activate
    # On Windows:
    venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    Your `requirements.txt` file should contain:
    ```
    streamlit
    google-generativeai
    PyPDF2
    ```
    Install them with the command:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Key:**
    -   In the root project folder, create a directory named `.streamlit`.
    -   Inside `.streamlit`, create a file named `secrets.toml`.
    -   Add your Google Gemini API key to this file:
        ```toml
        GOOGLE_API_KEY = "njonn***bhhb******hbi8"
        ```

5.  **Run the Streamlit App:**
    ```bash
    streamlit run main.py
    ```
