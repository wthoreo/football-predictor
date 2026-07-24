import pandas as pd
import glob
import os

def load_data(data_folder = "data"):
    files = glob.glob(os.path.join(data_folder, "*.csv"))
    dfs = [pd.read_csv(f) for f in files]
    df = pd.concat(dfs, ignore_index=True)
    return df

def clean_data(df):
    cols = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]
    df = df[cols].copy()
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
    df = df.sort_values("Date").reset_index(drop=True)
    return df

if __name__ == "__main__":
    df = load_data()
    df = clean_data(df)
    print(df.shape)
    print(df.head())
    print(df.dtypes)
