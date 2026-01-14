import pandas as pd
from config import RAW_DATA_PATH, PROCESSED_DATA_PATH


def load_data(path: str) -> pd.DataFrame:
    """
    Load dataset from CSV file.
    """
    df = pd.read_csv(path)
    return df


def basic_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform basic cleaning:
    - Lowercase all string columns
    - Strip extra spaces
    """
    df_cleaned = df.copy()

    for col in df_cleaned.select_dtypes(include="object").columns:
        df_cleaned[col] = df_cleaned[col].str.lower().str.strip()

    return df_cleaned


def save_processed_data(df: pd.DataFrame, path: str) -> None:
    """
    Save cleaned dataset.
    """
    df.to_csv(path, index=False)


if __name__ == "__main__":
    data = load_data(RAW_DATA_PATH)
    clean_data = basic_cleaning(data)
    save_processed_data(clean_data, PROCESSED_DATA_PATH)

    print("Data preprocessing completed successfully.")
