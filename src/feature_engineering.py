import pandas as pd
from sklearn.preprocessing import LabelEncoder
from config import PROCESSED_DATA_PATH


def load_processed_data() -> pd.DataFrame:
    """
    Load cleaned dataset.
    """
    return pd.read_csv(PROCESSED_DATA_PATH)


def encode_categorical_columns(df: pd.DataFrame):
    """
    Encode all categorical columns using Label Encoding.
    Returns encoded dataframe and encoders dictionary.
    """
    df_encoded = df.copy()
    encoders = {}

    categorical_cols = df_encoded.select_dtypes(include="object").columns

    for col in categorical_cols:
        le = LabelEncoder()
        df_encoded[col] = le.fit_transform(df_encoded[col])
        encoders[col] = le

    return df_encoded, encoders


if __name__ == "__main__":
    df = load_processed_data()
    df_encoded, encoders = encode_categorical_columns(df)

    print("Feature engineering completed.")
    print("Encoded shape:", df_encoded.shape)
