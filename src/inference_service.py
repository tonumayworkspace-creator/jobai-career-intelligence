import joblib
import pandas as pd
import numpy as np
import os
import logging

from config import MODEL_PATH

# -------------------
# Logging setup
# -------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)

# -------------------
# Paths
# -------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENCODER_PATH = os.path.join(BASE_DIR, "models", "encoders.pkl")

# -------------------
# Load artifacts
# -------------------
logger.info("Loading model and encoders...")
model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODER_PATH)
logger.info("Artifacts loaded successfully.")

# -------------------
# Constants
# -------------------
REQUIRED_FIELDS = [
    "city",
    "industry",
    "role",
    "package_lpa",
    "wfh",
    "applied",
    "application_status",
    "gap_allowed",
    "source"
]


# -------------------
# Core functions
# -------------------
def validate_input(data: dict):
    missing = [field for field in REQUIRED_FIELDS if field not in data]
    if missing:
        logger.warning(f"Missing fields: {missing}")
        return f"Missing fields: {', '.join(missing)}"
    return None


def safe_encode(sample_df):
    for col, le in encoders.items():
        if col in sample_df.columns:
            value = sample_df[col].iloc[0]
            if value not in le.classes_:
                logger.warning(f"Invalid value '{value}' for column '{col}'")
                return None, f"Invalid value '{value}' for field '{col}'"
            sample_df[col] = le.transform(sample_df[col])

    return sample_df, None


def predict_company(data: dict):
    logger.info(f"Prediction request received: {data}")

    error = validate_input(data)
    if error:
        return None, error

    df = pd.DataFrame([data])
    encoded_df, error = safe_encode(df)
    if error:
        return None, error

    prediction = model.predict(encoded_df)[0]
    company_encoder = encoders["company"]
    company = company_encoder.inverse_transform([prediction])[0]

    logger.info(f"Predicted company: {company}")
    return company, None


def recommend_companies(data: dict, top_k=5):
    logger.info(f"Recommendation request received: {data}")

    error = validate_input(data)
    if error:
        return None, error

    df = pd.DataFrame([data])
    encoded_df, error = safe_encode(df)
    if error:
        return None, error

    probs = model.predict_proba(encoded_df)[0]
    company_encoder = encoders["company"]

    top_indices = np.argsort(probs)[-top_k:][::-1]
    companies = company_encoder.inverse_transform(top_indices)

    logger.info(f"Recommended companies: {companies.tolist()}")
    return companies.tolist(), None
