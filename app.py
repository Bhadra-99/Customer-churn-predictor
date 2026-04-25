import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="Smart Customer Retention Predictor",
    page_icon="✈️",
    layout="wide"
)

with open("model.pkl", "rb") as file:
    saved_objects = pickle.load(file)

model = saved_objects["model"]
label_encoders = saved_objects["label_encoders"]

st.markdown(
    """
    <h1 style='text-align: center; color: #1f4e79;'>✈️ Smart Customer Retention Predictor</h1>
    <p style='text-align: center; font-size:18px;'>
    Travel Customer Churn Intelligence System using Random Forest
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Customer Profile Input")

    age = st.slider("Age", min_value=18, max_value=100, value=30)

    frequent_flyer = st.selectbox(
        "Frequent Flyer Status",
        list(label_encoders["frequent_flyer"].classes_)
    )

    annual_income_class = st.selectbox(
        "Annual Income Class",
        list(label_encoders["annual_income_class"].classes_)
    )

    services_opted = st.selectbox(
        "Number of Services Opted",
        [1, 2, 3, 4, 5, 6]
    )

    account_synced_to_social_media = st.selectbox(
        "Account Synced to Social Media",
        list(label_encoders["account_synced_to_social_media"].classes_)
    )

    booked_hotel_or_not = st.selectbox(
        "Booked Hotel or Not",
        list(label_encoders["booked_hotel_or_not"].classes_)
    )

with col2:
    st.subheader("Encoded Input Preview")

    input_df = pd.DataFrame({
        "age": [age],
        "frequent_flyer": [label_encoders["frequent_flyer"].transform([frequent_flyer])[0]],
        "annual_income_class": [label_encoders["annual_income_class"].transform([annual_income_class])[0]],
        "services_opted": [services_opted],
        "account_synced_to_social_media": [label_encoders["account_synced_to_social_media"].transform([account_synced_to_social_media])[0]],
        "booked_hotel_or_not": [label_encoders["booked_hotel_or_not"].transform([booked_hotel_or_not])[0]]
    })

    st.dataframe(input_df, use_container_width=True)

st.markdown("---")

if st.button("Analyze Churn Risk"):
    prediction = model.predict(input_df)[0]
    prediction_proba = model.predict_proba(input_df)[0]

    churn_probability = prediction_proba[1] * 100
    retention_probability = prediction_proba[0] * 100

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ High Churn Risk Detected")
        st.write("This customer is likely to stop using the service.")
        st.info("Suggested Action: Offer loyalty rewards, discounts, travel benefits, or personalized communication to improve retention.")
    else:
        st.success("✅ Low Churn Risk Detected")
        st.write("This customer is likely to continue using the service.")
        st.info("Suggested Action: Maintain customer satisfaction through good service quality and regular engagement.")

    st.subheader("Prediction Probability")

    m1, m2 = st.columns(2)
    m1.metric("Retention Probability", f"{retention_probability:.2f}%")
    m2.metric("Churn Probability", f"{churn_probability:.2f}%")

st.markdown("---")

st.caption("Smart Customer Retention Predictor | B.Tech Gen AI Final Project")