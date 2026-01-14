import os

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data paths
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "jobai_synthetic_dataset.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "jobai_cleaned.csv")

# Model path
MODEL_PATH = os.path.join(BASE_DIR, "models", "jobai_model.pkl")
