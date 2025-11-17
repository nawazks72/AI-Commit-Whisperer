import plotly.express as px

def plot_commit_timeline(df):
    return px.histogram(df, x='date', color='author', nbins=10, title='Commit Timeline')

def plot_commits_per_author(df):
    return px.bar(df['author'].value_counts(), title='Commits per Contributor')
