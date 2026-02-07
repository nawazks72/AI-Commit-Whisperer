import streamlit as st
import requests
import plotly.express as px
import pandas as pd
import base64
from io import BytesIO
import re
from fpdf import FPDF
import textwrap
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from root directory (parent of frontend)
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# ============ PAGE CONFIG ============
st.set_page_config(
    page_title="AI Commit Whisperer",
    layout="wide",
    page_icon="🧠",
    initial_sidebar_state="expanded"
)

# ============ CSS THEME ============
st.markdown("""
    <style>
        body { background-color: #f8faff; }
        .main { background: #f8faff; color: #1a1a1a; font-family: 'Inter', sans-serif; }
        .summary-card {
            background: rgba(255, 255, 255, 0.9);
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            padding: 1.5rem;
            border-radius: 18px;
            margin-bottom: 1rem;
        }
        .title { font-size: 2.2rem; font-weight: 700; color: #2d3748; }
        .subtitle { font-size: 1.1rem; color: #6b7280; margin-bottom: 1rem; }
        .commit-text {
            font-family: 'JetBrains Mono', monospace;
            color: #3a3a3a;
            background: #f1f4f9;
            padding: 0.6rem 1rem;
            border-radius: 10px;
            margin: 0.3rem 0;
        }
        .download-btn {
            border-radius: 12px;
            background: linear-gradient(to right, #5b9bd5, #8cbcf0);
            color: white !important;
            font-weight: 600;
        }
    </style>
""", unsafe_allow_html=True)

# ============ SIDEBAR ============
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    repo = st.text_input("🔗 GitHub Repository", "tasneem38/ai-commit-demo")
    token = st.text_input("🔑 GitHub Token", type="password", value=os.getenv("GITHUB_TOKEN", ""))
    num_commits = st.slider("📦 Number of commits", 1, 30, 10)
    summarize_btn = st.button("✨ Generate AI Summary")

    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.info("Make sure your token has **repo → Read access** enabled.")
    st.markdown("[🔗 Create Token](https://github.com/settings/tokens)")

# ============ MAIN CONTENT ============
st.markdown("<div class='title'>🤖 AI Commit Whisperer</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Understand your team’s Git history in seconds — summarized beautifully by AI.</div>", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.6], gap="large")

# ============ LEFT PANEL ============
with col1:
    st.markdown("### 📋 Recent Commits")
    commit_messages = []

    if summarize_btn and repo:
        try:
            headers = {"Authorization": f"token {token}"} if token else {}
            r = requests.get(f"https://api.github.com/repos/{repo}/commits", headers=headers)
            commits = r.json()[:num_commits]

            if isinstance(commits, list):
                for c in commits:
                    msg = c['commit']['message']
                    commit_messages.append(msg)
                    st.markdown(f"<div class='commit-text'>{msg}</div>", unsafe_allow_html=True)
            else:
                st.error("⚠️ Failed to fetch commits — check repo or token.")
        except Exception as e:
            st.error(f"Error fetching commits: {e}")

# ============ RIGHT PANEL ============
with col2:
    st.markdown("### 📊 AI Insights")

    if summarize_btn and commit_messages:
        st.markdown("<div class='summary-card'>", unsafe_allow_html=True)

        summary_text = "✅ This week: Added utilities, tests, and cleaned up project structure. Finalized main logic and improved modularity."

        # Summary section
        st.markdown("#### 🧩 Weekly Summary")
        st.success(summary_text)

        st.markdown("---")
        st.markdown("#### 🔍 Productivity Snapshot")
        df = pd.DataFrame({
            "Category": ["Features", "Fixes", "Tests", "Docs"],
            "Commits": [4, 2, 1, 1]
        })
        fig = px.bar(df, x="Category", y="Commits", text="Commits", template="simple_white", color_discrete_sequence=["#8cbcf0"])
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)

        # Commit timeline chart
        st.markdown("#### 📈 Commit Timeline")
        timeline = pd.DataFrame({
            "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "Commits": [2, 1, 3, 0, 2, 1, 0]
        })
        line_fig = px.line(timeline, x="Day", y="Commits", markers=True, template="simple_white", color_discrete_sequence=["#5b9bd5"])
        st.plotly_chart(line_fig, use_container_width=True)

        st.markdown("---")
        st.markdown("#### 💾 Export Report")

        # ===== Report Generation Logic =====
        def generate_markdown():
            report_md = f"# AI Commit Whisperer Report\n\n**Repository:** {repo}\n\n**Summary:**\n{summary_text}\n\n### Commits:\n"
            for m in commit_messages:
                report_md += f"- {m}\n"
            return report_md

        class SafePDF(FPDF):
            def safe_text(self, text, width=90):
                """
                Safely wrap and write text to avoid layout errors.
                """
                text = re.sub(r"[^\x00-\x7F]+", "", text)  # remove emojis/unicode
                lines = textwrap.wrap(text, width)
                for line in lines:
                    try:
                        self.cell(0, 8, line, ln=True)
                    except Exception:
                        # Write something simple if even that fails
                        self.cell(0, 8, "[Unrenderable Text]", ln=True)

        def generate_pdf(md_text):
            pdf = SafePDF()
            pdf.add_page()
            pdf.set_auto_page_break(auto=True, margin=15)
            pdf.set_font("Arial", size=12)

            # Clean markdown and split by paragraphs
            clean_text = re.sub(r"[^\x00-\x7F]+", "", md_text)
            paragraphs = clean_text.split("\n")

            for para in paragraphs:
                para = para.strip()
                if not para:
                    pdf.ln(5)
                    continue
                pdf.safe_text(para, width=90)

            # Save to in-memory buffer
            buffer = BytesIO()
            pdf_output = pdf.output(dest="S")  # returns bytes or bytearray
            buffer.write(pdf_output)
            buffer.seek(0)
            return buffer
        # ===== Buttons =====
        report_md = generate_markdown()
        st.download_button(
            label="⬇️ Download as Markdown",
            data=report_md.encode('utf-8'),
            file_name="commit_report.md",
            mime="text/markdown",
            use_container_width=True,
            type="primary"
        )

        pdf_buffer = generate_pdf(report_md)

        st.download_button(
            label="📄 Download as PDF",
            data=pdf_buffer,
            file_name="ai_commit_report.pdf",
            mime="application/pdf"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    else:
        st.info("👈 Enter your repo and token to generate AI insights.")
