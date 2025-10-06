import streamlit as st
import pandas as pd
from PIL import Image
import os

def load_data():
    try:
        return pd.read_csv("cleaned_metadata.csv")
    except FileNotFoundError:
        st.error("❌ cleaned_metadata.csv not found.")
        return pd.DataFrame()

def load_image(path):
    if os.path.exists(path):
        return Image.open(path)
    else:
        st.warning(f"⚠️ Image not found: {path}")
        return None

st.set_page_config(page_title="CORD-19 Explorer", layout="wide")

st.title("🦠 CORD-19 Metadata Explorer")
st.markdown("Explore COVID-19 research trends using metadata from the CORD-19 dataset.")

df = load_data()
if df.empty:
    st.stop()

# Sidebar filter
year = st.sidebar.slider("Select Year", int(df['year'].min()), int(df['year'].max()), int(df['year'].max()))
filtered_df = df[df['year'] == year]

st.subheader(f"📄 Papers Published in {year}")
st.dataframe(filtered_df[['title', 'journal', 'publish_time']].head(10))

# Visualizations
st.subheader("📈 Publications Over Time")
img1 = load_image("plots/publications_by_year.png")
if img1: st.image(img1)

st.subheader("🏛️ Top Journals")
img2 = load_image("plots/top_journals.png")
if img2: st.image(img2)

st.subheader("🔤 Word Cloud of Titles")
img3 = load_image("plots/title_wordcloud.png")
if img3: st.image(img3)