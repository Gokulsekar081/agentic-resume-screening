import json
import os
from fastapi import FastAPI, UploadFile, HTTPException, Header
from fastapi.responses import JSONResponse
from app.parsepdf import parse_pdf
from app.agents.resume_extractor_agent import analyze_resume
from app.agents.jd_extractor_agent import analyze_jd
from app.agents.candidate_evaluation_agent import evaluate_candidate
from typing import Optional

app = FastAPI()

def validate_api_key(api_key: Optional[str]):
    # Check if the key is None, empty, or still the placeholder
    if not api_key or api_key.strip() == "" or "YOUR_API_KEY" in api_key:
        raise HTTPException(
            status_code=401, 
            detail="OpenAI API Key is missing. Please provide a valid key in the UI Sidebar or the .env file."
        )

@app.post("/screening/")
async def upload_resume(resume: UploadFile, x_openai_api_key: Optional[str] = Header(None)):
    """
    Endpoint to upload a resume file and optionally provide an API key.
    """
    print(f"Received resume file: {resume.filename}")
    
    # Use key from header if provided, otherwise check .env
    api_key = x_openai_api_key or os.getenv("OPENAI_API_KEY")
    
    # Validate the key before calling agents
    validate_api_key(api_key)

    try:
        # Extract text from resume
        resume_text = parse_pdf(resume.file)
        if not resume_text:
            raise HTTPException(status_code=400, detail="Could not extract text from resume.")

        # Extract details from resume
        candidate_details = analyze_resume(resume_text, api_key=api_key)
        if "error" in candidate_details:
            raise HTTPException(status_code=500, detail=f"Resume analysis failed: {candidate_details['error']}")

        # Extract JD details
        jd_path = os.path.join(os.path.dirname(__file__), "..", "resources", "job_description.pdf")
        if not os.path.exists(jd_path):
             raise HTTPException(status_code=500, detail="Job description file not found.")

        with open(jd_path, "rb") as file:
            jd_text = parse_pdf(file)
        
        jd_details = analyze_jd(jd_text, api_key=api_key)
        if "error" in jd_details:
            raise HTTPException(status_code=500, detail=f"JD analysis failed: {jd_details['error']}")

        # Evaluate candidate
        evaluation = evaluate_candidate(candidate_details, jd_details, api_key=api_key)
        if "error" in evaluation:
            raise HTTPException(status_code=500, detail=f"Evaluation failed: {evaluation['error']}")

        print("Evaluation result:", evaluation)
        return JSONResponse(content=evaluation)

    except HTTPException as he:
        raise he
    except Exception as e:
        print(f"Server error: {e}")
        raise HTTPException(status_code=500, detail=str(e))