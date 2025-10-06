import pandas as pd

def load_metadata(filepath='metadata.csv'):
    """Load the metadata CSV and return a DataFrame."""
    try:
        df = pd.read_csv(filepath, low_memory=False)
        return df
    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")
        return pd.DataFrame()
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return pd.DataFrame()

def explore_data(df):
    """Print basic info and missing value summary."""
    if df.empty:
        print("⚠️ DataFrame is empty. Cannot explore.")
        return

    print("\n🔹 First 5 rows:")
    print(df.head())

    print("\n🔹 DataFrame Info:")
    print(df.info())

    print(f"\n🔹 Shape: {df.shape[0]} rows × {df.shape[1]} columns")

    print("\n🔹 Missing values in key columns:")
    important_cols = ['title', 'abstract', 'publish_time', 'journal', 'authors']
    print(df[important_cols].isnull().sum())

    print("\n🔹 Summary of numerical columns:")
    print(df.describe())

if __name__ == "__main__":
    df = load_metadata()
    explore_data(df)