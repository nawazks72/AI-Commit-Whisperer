import os, requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("GITHUB_TOKEN")
repo = "tasneem38/BharatVerse"  # change to yours
url = f"https://api.github.com/repos/{repo}/commits"
headers = {"Authorization": f"token {token}"}

r = requests.get(url, headers=headers)
print("Status:", r.status_code)
print(r.text[:300])
