import pandas as pd

def load_and_clean_data(path):
    df = pd.read_csv(path)

    df["country"] = df["country"].fillna("Unknown")
    df["director"] = df["director"].fillna("Not Available")
    df["cast"] = df["cast"].fillna("Not Available")

    df.drop_duplicates(inplace=True)

    df["date_added"] = pd.to_datetime(df["date_added"])

    return df