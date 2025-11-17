from fpdf import FPDF

def generate_markdown(commits, summary, since, until):
    md = f"# 🗓️ Week Summary ({since}–{until})\n"
    md += summary + "\n\n## Commits\n"
    for c in commits:
        md += f"- [{c['date'].strftime('%Y-%m-%d')}] {c['author']}: {c['message']}\n"
    return md

def export_pdf(md_text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    for line in md_text.split('\n'):
        pdf.cell(0, 10, line, ln=1)
    return pdf.output(dest="S").encode('latin-1')
