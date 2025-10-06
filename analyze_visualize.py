# analyze_visualize.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

def load_cleaned_data(filepath='cleaned_metadata.csv'):
    try:
        return pd.read_csv(filepath, low_memory=False)
    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")
        return pd.DataFrame()

def ensure_plot_folder():
    """Ensure 'plots/' folder exists."""
    os.makedirs("plots", exist_ok=True)

def plot_publications_by_year(df):
    """Plot number of publications per year."""
    if 'year' not in df.columns:
        print("⚠️ 'year' column missing.")
        return

    year_counts = df['year'].value_counts().sort_index()
    plt.figure(figsize=(10, 5))
    sns.lineplot(x=year_counts.index, y=year_counts.values)
    plt.title("Publications Over Time")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.tight_layout()
    plt.savefig("plots/publications_by_year.png")
    plt.close()

def plot_top_journals(df, top_n=10):
    """Plot top publishing journals."""
    if 'journal' not in df.columns:
        print("⚠️ 'journal' column missing.")
        return

    journal_counts = df['journal'].value_counts().head(top_n)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=journal_counts.values, y=journal_counts.index)
    plt.title(f"Top {top_n} Journals")
    plt.xlabel("Number of Papers")
    plt.tight_layout()
    plt.savefig("plots/top_journals.png")
    plt.close()

def generate_wordcloud(df):
    """Generate word cloud from titles."""
    if 'title' not in df.columns:
        print("⚠️ 'title' column missing.")
        return

    text = ' '.join(df['title'].dropna())
    wc = WordCloud(width=800, height=400, background_color='white').generate(text)
    wc.to_file("plots/title_wordcloud.png")

if __name__ == "__main__":
    ensure_plot_folder()
    df = load_cleaned_data()
    if not df.empty:
        plot_publications_by_year(df)
        plot_top_journals(df)
        generate_wordcloud(df)
        print("✅ Visualizations saved in plots/")