
---

### 2. Install Dependencies

Backend
cd backend
pip install -r requirements.txt

Frontend
cd ../frontend
pip install -r requirements.txt


---

### 3. (Optional) Configure `config.yaml`

Customize your project settings, model choices, and dashboard defaults in `config.yaml`.

---

### 4. Obtain a GitHub Personal Access Token

- Go to [github.com/settings/tokens](https://github.com/settings/tokens)
- Generate a token with `repo` access
- Paste your token into the dashboard sidebar or `.env` (do **not** share this file)

---

### 5. Start Backend and Frontend

Start FastAPI backend
cd backend
uvicorn main:app --reload

Start Streamlit frontend
cd ../frontend
streamlit run app.py


---

### 6. Using the Dashboard

- Enter your token, repo, branch, and reporting interval
- Click “Fetch & Summarize” for instant results
- View raw commits, AI-generated summary, charts, and productivity insights
- Export your report as Markdown or PDF

---

## 🎨 Customization

- **Model Settings:** Edit `config.yaml` to change AI model or settings
- **Report Formats:** Enable/disable export types in config
- **Slack/Discord:** Add webhook URLs in config to enable automated posting
- **Styling/Features:** Toggle moodboard, timeline, or highlight panels as needed

---

## 🤖 Developer Notes

- Backend and frontend are modular; deploy together or separately
- Error handling, rate limiting, and CORS are implemented for robustness
- Extend with unit tests, Dockerfiles, or additional integrations as needed

---

## 📢 License

Open source, MIT licensed. Contributions are welcome!

---

## 📱 Contact & Support

Raise issues [on GitHub](https://github.com/tasneem38/ai-commit-whisperer), or reach out via email listed in the repo.

---

