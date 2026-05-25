import pandas as pd

def clean_data(df):
    df = df.drop_duplicates()
    df["Product Base Margin"] = df["Product Base Margin"].fillna(df["Product Base Margin"].median())
    return df

if __name__ == "__main__":
    df = pd.read_csv("../data/raw/superstore.csv")
    df = clean_data(df)
    df.to_csv("../data/cleaned/superstore_cleaned.csv", index=False)
