from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import CANDIDATE_EVALUATION
import json

# Load environment variables
load_dotenv()

def evaluate_candidate(candidate_details: dict, jd: dict, api_key: str = None) -> dict:
    """
    Evaluates candidate against job description and returns structured JSON.
    """
    client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
    
    # Use replace instead of format to avoid errors with potential curly braces
    prompt = CANDIDATE_EVALUATION.replace("{resume_json}", json.dumps(candidate_details, indent=2))
    prompt = prompt.replace("{jd_json}", json.dumps(jd, indent=2))
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content
        print("Response from Candidate Evaluation Agent:", content)
        return json.loads(content)
    except Exception as e:
        print(f"Error in evaluate_candidate: {e}")
        return {"error": str(e)}