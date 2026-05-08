import pandas as pd

def load_dataset_from_csv(file: str) -> pd.DataFrame:
    return pd.read_csv(file)

def load_dataset_from_parquet(file: str) -> pd.DataFrame:
    return pd.read_parquet(file)

def save_dataset_as_csv(name: str, dataset: pd.DataFrame) -> None:
    dataset.to_csv(f"../data/{name}_cleaned.csv", index=False)