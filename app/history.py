
import streamlit as st
import pandas as pd

from database import get_prediction_history


def render_prediction_history():

    history = get_prediction_history()

    st.markdown("---")
    st.markdown("### Previous predictions")

    if not history:
        st.info("No previous predictions available.")
        return

    records = []

    for row in history:

        records.append({
            "ID": row[0],
            "Date & Time": row[10],
            "Age": row[8],
            "Glucose (mg/dL)": row[2],
            "Blood Pressure": row[3],
            "BMI": row[6],
            "Insulin": row[5],
            "Prediction": (
                "Higher Risk" if row[9] == 1
                else "Lower Risk"
            )
        })

    df = pd.DataFrame(records)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Total predictions saved: {len(records)}"
    )
