#The code below is responsible for transforming the bronze dataset into gold
import pandas as pd

def extracao_dados(path:str) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin1")
    print(f"Extracted: {df.shape[0]} rows, {df.shape[1]} loaded columns. ")
    return df 

