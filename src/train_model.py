import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from feature_engineering import load_processed_data, encode_categorical_columns
from config import MODEL_PATH
import os


ENCODER_PATH = os.path.join(os.path.dirname(MODEL_PATH), "encoders.pkl")


def train():
    # Load and encode data
    df = load_processed_data()
    df_encoded, encoders = encode_categorical_columns(df)

    # Features and target
    X = df_encoded.drop(columns=["company"])
    y = df_encoded["company"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Model
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Evaluation
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print(f"Model trained successfully. Accuracy: {acc:.4f}")

    # Save model and encoders
    joblib.dump(model, MODEL_PATH)
    joblib.dump(encoders, ENCODER_PATH)

    print(f"Model saved to: {MODEL_PATH}")
    print(f"Encoders saved to: {ENCODER_PATH}")


if __name__ == "__main__":
    train()
