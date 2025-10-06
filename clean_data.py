# clean_data.py

import pandas as pd

def clean_metadata(df):
    """Clean and prepare metadata DataFrame."""
    if df.empty:
        print("⚠️ Cannot clean an empty DataFrame.")
        return df

    # Drop rows missing critical fields
    df = df.dropna(subset=['title', 'publish_time'])

    # Convert publish_time to datetime
    try:
        df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    except Exception as e:
        print(f"❌ Error converting publish_time: {e}")

    # Extract year from publish_time
    df['year'] = df['publish_time'].dt.year

    # Create abstract word count
    df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(x.split()))

    return df

if __name__ == "__main__":
    from load_data import load_metadata

    df_raw = load_metadata()
    df_clean = clean_metadata(df_raw)

    if not df_clean.empty:
        try:
            df_clean.to_csv('cleaned_metadata.csv', index=False)
            print("✅ Cleaned data saved to cleaned_metadata.csv")
        except Exception as e:
            print(f"❌ Error saving cleaned data: {e}")