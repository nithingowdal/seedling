from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services import fetch_github_issue, analyze_issue_with_gemini
import os

app = FastAPI(title="GitHub Issue Assistant API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    repo_url: str
    issue_number: int

@app.get("/")
def read_root():
    return {"message": "GitHub Issue Assistant API is running"}

@app.post("/analyze")
def analyze_issue(request: AnalyzeRequest):
    # 1. Fetch data from GitHub
    issue_data = fetch_github_issue(request.repo_url, request.issue_number)
    
    if "error" in issue_data:
        raise HTTPException(status_code=400, detail=issue_data["error"])
    
    # 2. Analyze with Gemini
    analysis_result = analyze_issue_with_gemini(issue_data)
    
    if "error" in analysis_result:
        raise HTTPException(status_code=500, detail=analysis_result["error"])
        
    return analysis_result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
