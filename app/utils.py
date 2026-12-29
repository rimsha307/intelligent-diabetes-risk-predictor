
import pandas as pd
import numpy as np

# Features must follow the same order and names
# used during model training.
FEATURE_COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age"
]


def prepare_input(patient_data):

    # Check required measurements
    required_fields = [
        "Glucose",
        "BloodPressure",
        "BMI"
    ]

    for field in required_fields:
        if patient_data[field] <= 0:
            return None, f"{field} must be greater than zero."

    # Create DataFrame in the correct feature order
    input_data = pd.DataFrame(
        [patient_data],
        columns=FEATURE_COLUMNS
    )

    # Convert zero placeholders into missing values
    zero_columns = [
        "Glucose",
        "BloodPressure",
        "SkinThickness",
        "Insulin",
        "BMI"
    ]

    for column in zero_columns:
        if input_data.loc[0, column] == 0:
            input_data.loc[0, column] = np.nan

    return input_data, None
