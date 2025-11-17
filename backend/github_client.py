# backend/github_client.py
import os, requests
from dotenv import load_dotenv

load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def fetch_commits(repo: str, limit: int = 20):
    url = f"https://api.github.com/repos/{repo}/commits?per_page={limit}"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception(f"Error fetching commits: {response.status_code} {response.text}")

    return response.json()
