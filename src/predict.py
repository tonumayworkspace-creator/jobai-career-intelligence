import pandas as pd
import joblib
import os

from config import MODEL_PATH

ENCODER_PATH = os.path.join(os.path.dirname(MODEL_PATH), "encoders.pkl")


def predict_sample():
    # Load model and encoders
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODER_PATH)

    # Example input (simulating real user input)
    sample = {
        "city": "bangalore",
        "industry": "it",
        "role": "data scientist",
        "package_lpa": 12.0,
        "wfh": "yes",
        "applied": "no",
        "application_status": "not_applied",
        "gap_allowed": "yes",
        "source": "linkedin"
    }

    sample_df = pd.DataFrame([sample])

    # Encode input using trained encoders
    for col, le in encoders.items():
        if col in sample_df.columns:
            sample_df[col] = le.transform(sample_df[col])

    # Predict
    prediction = model.predict(sample_df)[0]

    # Decode company
    company_encoder = encoders["company"]
    predicted_company = company_encoder.inverse_transform([prediction])[0]

    print("Predicted Company:", predicted_company)


if __name__ == "__main__":
    predict_sample()
