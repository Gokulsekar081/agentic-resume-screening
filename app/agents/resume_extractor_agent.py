from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import EXTRACT_CANDIDATE_DETAILS
import json

# Load environment variables
load_dotenv()

def analyze_resume(text: str, api_key: str = None) -> dict:
    """
    Analyzes resume text and returns structured JSON.
    """
    client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
    # Use replace instead of format to avoid errors with curly braces in resume text
    prompt = EXTRACT_CANDIDATE_DETAILS.replace("{resume_text}", text)
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content
        print("Response from Resume Extractor Agent:", content)
        return json.loads(content)
    except Exception as e:
        print(f"Error in analyze_resume: {e}")
        return {"error": str(e)}