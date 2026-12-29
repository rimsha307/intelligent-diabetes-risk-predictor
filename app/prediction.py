
import joblib
from pathlib import Path

from utils import prepare_input

# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model file location
MODEL_PATH = BASE_DIR / "models" / "diabetes_model.pkl"


# Load trained model
def load_model():
    return joblib.load(MODEL_PATH)


# Generate diabetes prediction
def predict_diabetes(patient_data):

    # Prepare patient input
    input_data, error = prepare_input(patient_data)

    if error:
        return None, error

    # Load trained model
    model = load_model()

    # Generate prediction
    prediction = model.predict(input_data)[0]

    return int(prediction), None
