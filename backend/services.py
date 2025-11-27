import os
import requests
import google.generativeai as genai
import json
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

from functools import lru_cache

@lru_cache(maxsize=100)
def fetch_github_issue(repo_url: str, issue_number: int):
    """
    Fetches issue details from GitHub API.
    Cached to improve speed and reduce API calls.
    """
    try:
        # Extract owner and repo from URL
        parts = repo_url.strip("/").split("/")
        if len(parts) < 2:
            raise ValueError("Invalid GitHub URL format")
        
        owner = parts[-2]
        repo = parts[-1]
        
        api_url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}"
        headers = {"Accept": "application/vnd.github.v3+json"}
        
        if GITHUB_TOKEN:
            headers["Authorization"] = f"token {GITHUB_TOKEN}"
            
        response = requests.get(api_url, headers=headers)
        
        if response.status_code == 404:
            return {"error": "Issue not found or repository is private."}
        elif response.status_code != 200:
            return {"error": f"GitHub API Error: {response.status_code}"}
            
        issue_data = response.json()
        
        # Fetch comments
        comments_url = issue_data.get("comments_url")
        comments_data = []
        if comments_url:
            comments_response = requests.get(comments_url, headers=headers)
            if comments_response.status_code == 200:
                comments_data = comments_response.json()
        
        return {
            "title": issue_data.get("title"),
            "body": issue_data.get("body"),
            "user": issue_data.get("user", {}).get("login"),
            "comments": [c.get("body") for c in comments_data]
        }
        
    except Exception as e:
        return {"error": str(e)}

def truncate_text(text: str, max_chars: int = 2000) -> str:
    """Truncates text to avoid hitting token limits."""
    if not text:
        return ""
    return text[:max_chars] + "..." if len(text) > max_chars else text

def analyze_issue_with_gemini(issue_data: dict):
    """
    Sends issue data to Gemini for analysis.
    Uses robust prompting and handles edge cases.
    """
    if "error" in issue_data:
        return issue_data

    if not GEMINI_API_KEY:
        return {"error": "Gemini API Key is missing."}

    # Truncate inputs to handle very long issues (Edge Case Handling)
    title = truncate_text(issue_data.get('title', ''), 500)
    body = truncate_text(issue_data.get('body', ''), 4000)
    comments = [truncate_text(c, 1000) for c in issue_data.get('comments', [])[:5]] # Limit to top 5 comments

    prompt = f"""
    You are an expert software engineering assistant. Analyze the GitHub issue below.
    
    CONTEXT:
    - Title: {title}
    - Body: {body}
    - Comments: {comments}
    
    TASK:
    Generate a JSON response following this EXACT structure:
    {{
        "summary": "Concise 1-sentence summary of the problem.",
        "type": "One of: bug, feature_request, documentation, question, other",
        "priority_score": 1-5 (int),
        "priority_justification": "Short reason for the score.",
        "suggested_labels": ["label1", "label2"],
        "potential_impact": "Impact on users or system."
    }}
    
    GUIDELINES:
    - If the body is empty, infer from the title.
    - If it's a crash/panic, priority is likely 4 or 5.
    - If it's a typo/doc fix, priority is 1 or 2.
    - Return ONLY raw JSON. No markdown formatting.
    """
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(prompt)
        
        text_response = response.text.strip()
        if text_response.startswith("```json"):
            text_response = text_response[7:]
        if text_response.endswith("```"):
            text_response = text_response[:-3]
            
        return json.loads(text_response)
    except Exception as e:
        return {"error": f"AI Analysis Failed: {str(e)}"}
