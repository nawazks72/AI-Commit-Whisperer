from transformers import pipeline

# load once on startup
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_commits(commits):
    messages = [c["commit"]["message"] for c in commits if "commit" in c]
    combined = " ".join(messages)
    if len(combined) < 50:
        return "Not enough text to summarize."
    
    result = summarizer(combined, max_length=120, min_length=40, do_sample=False)
    return result[0]["summary_text"]
