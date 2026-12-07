
import streamlit as st
import pandas as pd
import joblib

# Load saved model
model_data = joblib.load("decision_tree_model.pkl")

model = model_data['model']
scaler = model_data['scaler']
features = model_data['features']

# Page configuration
st.set_page_config(
    page_title="Risk Alert Classifier",
    page_icon="⚠️",
    layout="wide"
)

# Application title
st.title("⚠️ Risk Alert Classifier")
st.write("Customer Risk Prediction System")

st.divider()

st.subheader("Enter Customer Details")

# Input form
input_data = {}

col1, col2 = st.columns(2)

for i, feature in enumerate(features):

    with col1 if i % 2 == 0 else col2:

        input_data[feature] = st.number_input(
            feature,
            value=0.0,
            key=feature
        )

st.divider()

# Prediction
if st.button("Predict Risk", type="primary"):

    input_df = pd.DataFrame(
        [input_data],
        columns=features
    )

    # Apply the same scaling
    scaled_data = scaler.transform(input_df)

    # Predict
    prediction = model.predict(scaled_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:

        st.error("HIGH RISK CUSTOMER")

    else:

        st.success("NON-RISK CUSTOMER")

    # Prediction probability
    if hasattr(model, "predict_proba"):

        probability = model.predict_proba(scaled_data)[0]

        risk_index = list(model.classes_).index(1)

        risk_probability = probability[risk_index]

        st.metric(
            "Risk Probability",
            f"{risk_probability * 100:.2f}%"
        )

st.divider()

st.caption("Risk Alert Classifier | Machine Learning Project")
