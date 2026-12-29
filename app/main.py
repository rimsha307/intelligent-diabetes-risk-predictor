import streamlit as st
import streamlit.components.v1 as components

from database import create_table, save_prediction
from prediction import predict_diabetes
from styles import apply_styles
from helpers import reading_row
from history import render_prediction_history


# --------------------------------------------------
# 1. Page setup
# --------------------------------------------------

st.set_page_config(
    page_title="Diabetes Risk Predictor",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_table()
apply_styles()


# --------------------------------------------------
# 2. Page title
# --------------------------------------------------

st.markdown("""
<div class="title-wrap">
    <h1>Diabetes risk predictor</h1>
    <p>Enter a patient's health measurements to get a machine-learning estimate of diabetes risk.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. Patient form and prediction result
# --------------------------------------------------

left, right = st.columns([3, 2], gap="large")

with left:
    st.markdown('<div class="panel-title">Patient details</div>', unsafe_allow_html=True)
    st.caption(
    "Please enter the individual's measurements before generating a prediction. "
    "Default values are provided for demonstration purposes only."
    )
    with st.form("diabetes_form"):
        st.markdown('<div class="group-label">Background</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)

        with c1:
            age = st.number_input("Age (years)", min_value=1, max_value=120, value=30)
        with c2:
            pregnancies = st.number_input(
                "Pregnancies", min_value=0, max_value=20, value=0,
                help="Enter 0 if not applicable."
            )
        with c3:
            diabetes_pedigree = st.number_input(
                "Diabetes pedigree", min_value=0.0, max_value=3.0, value=0.5,
                help="A score for family history of diabetes."
            )

        st.markdown(
            '<div class="group-label" style="margin-top:14px">Blood tests</div>',
            unsafe_allow_html=True
        )
        c4, c5, c6 = st.columns(3)

        with c4:
            glucose = st.number_input(
                "Glucose (mg/dL)", min_value=0.0, max_value=300.0, value=120.0,
                help="Plasma glucose concentration."
            )
        with c5:
            insulin = st.number_input(
                "Insulin (µU/mL)", min_value=0.0, max_value=900.0, value=80.0,
                help="2-hour serum insulin."
            )
        with c6:
            blood_pressure = st.number_input(
                "Blood pressure (mm Hg)", min_value=0.0, max_value=200.0, value=70.0,
                help="Diastolic blood pressure."
            )

        st.markdown(
            '<div class="group-label" style="margin-top:14px">Body measurements</div>',
            unsafe_allow_html=True
        )
        c7, c8, _ = st.columns(3)

        with c7:
            bmi = st.number_input(
                "BMI (kg/m²)", min_value=0.0, max_value=80.0, value=25.0,
                help="Body mass index."
            )
        with c8:
            skin_thickness = st.number_input(
                "Skin thickness (mm)", min_value=0.0, max_value=100.0, value=20.0,
                help="Triceps skin fold thickness."
            )

        submitted = st.form_submit_button("Predict risk", use_container_width=True)


with right:
    st.markdown('<div class="panel-title">Result</div>', unsafe_allow_html=True)

    if not submitted:
        st.markdown(
            '<div class="empty-state">Fill in the patient details and select '
            '<b>Predict risk</b>. The result and a breakdown of key readings '
            'will appear here.</div>',
            unsafe_allow_html=True
        )
    else:
        patient_data = {
            "Pregnancies": pregnancies,
            "Glucose": glucose,
            "BloodPressure": blood_pressure,
            "SkinThickness": skin_thickness,
            "Insulin": insulin,
            "BMI": bmi,
            "DiabetesPedigreeFunction": diabetes_pedigree,
            "Age": age,
        }

        with st.spinner("Analysing..."):
            prediction, error = predict_diabetes(patient_data)

        if error:
            st.error(error)
        else:
            save_prediction(patient_data, prediction)

            if prediction == 1:
                st.markdown("""
                <div class="result-card high">
                    <h3>Higher diabetes risk</h3>
                    <p>The model predicts a higher likelihood of diabetes.
                    Consider discussing these results with a healthcare professional.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="result-card low">
                    <h3>Lower diabetes risk</h3>
                    <p>The model predicts a lower likelihood of diabetes.
                    Regular check-ups and a healthy lifestyle are still recommended.</p>
                </div>
                """, unsafe_allow_html=True)

            rows = (
                reading_row("Glucose", glucose, "mg/dL", 140, 200, 300,
                            ("In the normal range", "Raised", "High")),
                reading_row("Blood pressure", blood_pressure, "mm Hg", 80, 90, 130,
                            ("In the normal range", "Slightly raised", "High")),
                reading_row("BMI", bmi, "kg/m²", 25, 30, 45,
                            ("Normal/underweight", "Overweight", "Obese")),
            )
            st.markdown(
                '<div class="readings"><div class="readings-title">Key readings</div>'
                + "".join(rows) + "</div>",
                unsafe_allow_html=True
            )

# Previous prediction records
render_prediction_history()
# --------------------------------------------------
# 4. Disclaimer and input convenience
# --------------------------------------------------

st.markdown(
    '<div class="disclaimer">For educational purposes only. Predictions are not a '
    'medical diagnosis and do not replace professional medical advice.</div>',
    unsafe_allow_html=True
)

components.html("""
<script>
const doc = window.parent.document;

function selectAll(e) {
    const el = e.target;
    if (el && el.tagName === "INPUT" && el.closest('[data-testid="stNumberInput"]')) {
        setTimeout(() => el.select(), 0);
    }
}

if (!doc.__selectAllBound) {
    doc.__selectAllBound = true;
    doc.addEventListener("focusin", selectAll);
    doc.addEventListener("click", selectAll);
}
</script>
""", height=0)
