from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from github_client import fetch_commits
from summarizer import summarize_commits

app = FastAPI(title="AI Commit Whisperer API")

# CORS for local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Welcome to AI Commit Whisperer API 🚀"}

@app.get("/summarize")
def summarize_repo(repo: str = Query(..., description="GitHub repo in owner/name format"), limit: int = 20):
    try:
        commits = fetch_commits(repo, limit)
        if not commits:
            return {"summary": "No commits found."}
        summary = summarize_commits(commits)
        return {"repo": repo, "summary": summary, "total_commits": len(commits)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
