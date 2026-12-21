#The code below is responsible for transforming the bronze dataset into gold
import pandas as pd

def data_extraction(path:str) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin1")
    print(f"Extracted: {df.shape[0]} rows, {df.shape[1]} loaded columns. ")
    return df 

def data_transformation(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    df = df.dropna(subset=["Person ID", "Occupation"])
    print(f"Transform: {df.shape[0]}rows.")
    return df

def load_data(df: pd.DataFrame, path: str):
    df.to_csv(path, index=False)
    print(f"Load: Data saved in {path}")

if __name__ == "__main__":
    df = data_extraction("data/raw/Sleep_health_and_lifestyle_dataset.csv")
    df = data_transformation(df)
    load_data(df, "data/processed/Sleep_health_and_lifestyle_Gold.csv")