# 📄 Agentic Resume Screening App

[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![OpenAI](https://img.shields.io/badge/AI-OpenAI%20GPT--4o--mini-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)

An intelligent, multi-agent system designed to automate the initial screening of resumes. This tool compares candidate profiles against specific job descriptions using LLM-powered agents to provide accurate evaluations, match percentages, and actionable feedback.

---

## 🔥 Key Features

- **Multi-Agent Architecture**: Separate agents for Resume Extraction, JD Analysis, and Candidate Evaluation.
- **Dynamic Skill Matching**: Goes beyond keyword matching to understand context (e.g., recognizing that "DevOps" experience covers "CI/CD" requirements).
- **Interactive UI**: A sleek, user-friendly Streamlit dashboard for uploading resumes and viewing results.
- **Secure API Key Handling**: Provide your OpenAI API key directly through the UI sidebar for instant processing.
- **Robust PDF Parsing**: Extracts text reliably from various PDF formats.

---

## 🛠️ Technology Stack

- **Backend**: Python, FastAPI, Uvicorn
- **Frontend**: Streamlit
- **AI Models**: OpenAI GPT-4o-mini
- **Parsing**: PyPDF2
- **Environment**: Python-Dotenv

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- An OpenAI API Key ([Get one here](https://platform.openai.com/account/api-keys))

### 2. Installation

1. **Clone the repository:**
   ```bash
   git clone <your-github-link-here>
   cd agentic-resume-screening
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Setup (Optional):**
   You can create a `.env` file in the root directory and add your key:
   ```env
   OPENAI_API_KEY=your_key_here
   ```
   *Alternatively, you can simply paste the key into the app's sidebar when it's running.*

---

## 🏃 How to Run

### Step 1: Start the Backend API
```bash
uvicorn app.main:app --reload
```
The API serves at `http://127.0.0.1:8000`.

### Step 2: Start the Streamlit UI
Open a new terminal window:
```bash
streamlit run ui/app.py
```
The app will open automatically at `http://localhost:8501`.

---

## 📊 How it Works

1. **Upload**: User uploads a candidate's resume in PDF format.
2. **Analysis**:
   - `Resume Extractor Agent` parses the PDF and extracts structured candidate data.
   - `JD Extractor Agent` reads the job description stored in `resources/job_description.pdf`.
3. **Evaluation**: `Candidate Evaluation Agent` compares both profiles and generates a decision (Selected/Rejected) with an explanation.
4. **Result**: The UI displays the status, a skill match percentage, and detailed feedback.

---

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License
This project is licensed under the MIT License.
