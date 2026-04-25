import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="ChurnVision AI | Customer Retention Intelligence",
    page_icon="✈️",
    layout="wide"
)

# Load Model
with open("model.pkl", "rb") as file:
    saved_objects = pickle.load(file)

model = saved_objects["model"]
label_encoders = saved_objects["label_encoders"]

# Premium CSS
st.markdown("""
<style>
.stApp {
    background:
    radial-gradient(circle at top left, rgba(59,130,246,0.25), transparent 30%),
    radial-gradient(circle at top right, rgba(34,211,238,0.18), transparent 25%),
    linear-gradient(135deg, #020617, #0f172a 45%, #111827);
    color: #ffffff;
}

[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    padding: 45px;
    border-radius: 32px;
    background:
    linear-gradient(135deg, rgba(37,99,235,0.96), rgba(6,182,212,0.88)),
    url("https://images.unsplash.com/photo-1436491865332-7a61a109cc05");
    background-size: cover;
    background-blend-mode: overlay;
    text-align: center;
    box-shadow: 0px 25px 60px rgba(0,0,0,0.42);
    border: 1px solid rgba(255,255,255,0.25);
}

.hero h1 {
    font-size: 52px;
    margin-bottom: 8px;
}

.hero p {
    font-size: 19px;
    color: #e0f2fe;
}

.badge {
    display: inline-block;
    padding: 8px 18px;
    border-radius: 999px;
    background: rgba(255,255,255,0.18);
    color: #f8fafc;
    font-size: 14px;
    margin-bottom: 14px;
}

.glass-card {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.20);
    border-radius: 26px;
    padding: 26px;
    box-shadow: 0px 14px 35px rgba(0,0,0,0.30);
    backdrop-filter: blur(18px);
    margin-bottom: 18px;
}

.white-card {
    background: rgba(255,255,255,0.97);
    color: #0f172a;
    border-radius: 28px;
    padding: 28px;
    box-shadow: 0px 18px 45px rgba(0,0,0,0.28);
    margin-bottom: 20px;
}

.gold-card {
    background: linear-gradient(135deg, #fef3c7, #fbbf24);
    color: #78350f;
    border-radius: 26px;
    padding: 26px;
    box-shadow: 0px 16px 35px rgba(245,158,11,0.30);
}

.result-danger {
    background: linear-gradient(135deg, #7f1d1d, #ef4444);
    padding: 32px;
    border-radius: 28px;
    color: white;
    font-size: 25px;
    font-weight: 800;
    box-shadow: 0px 18px 40px rgba(239,68,68,0.38);
}

.result-success {
    background: linear-gradient(135deg, #064e3b, #22c55e);
    padding: 32px;
    border-radius: 28px;
    color: white;
    font-size: 25px;
    font-weight: 800;
    box-shadow: 0px 18px 40px rgba(34,197,94,0.38);
}

.metric-card {
    background: rgba(255,255,255,0.98);
    color: #0f172a;
    padding: 28px;
    border-radius: 28px;
    text-align: center;
    box-shadow: 0px 16px 40px rgba(0,0,0,0.28);
}

.pipeline {
    background: linear-gradient(135deg, #eff6ff, #e0f2fe);
    color: #0f172a;
    border-radius: 24px;
    padding: 22px;
    font-size: 18px;
    text-align: center;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #cbd5e1;
    padding: 20px;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #06b6d4, #22c55e);
    color: white;
    border: none;
    padding: 16px 25px;
    border-radius: 18px;
    font-size: 20px;
    font-weight: 800;
    box-shadow: 0px 10px 30px rgba(37,99,235,0.45);
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #0891b2, #16a34a);
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero">
    <span class="badge">AI Dashboard • Machine Learning • Travel Analytics</span>
    <h1>✈️ ChurnVision AI</h1>
    <p>Premium Customer Retention Intelligence System using Random Forest</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# Executive Cards
a, b, c, d = st.columns(4)

with a:
    st.markdown("""
    <div class="glass-card">
        <h3>🎯 Problem</h3>
        <p>Customers may stop using travel services without early warning.</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="glass-card">
        <h3>🧠 Solution</h3>
        <p>Predict churn risk using trained Machine Learning model.</p>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="glass-card">
        <h3>📊 Output</h3>
        <p>Risk category, churn probability and retention probability.</p>
    </div>
    """, unsafe_allow_html=True)

with d:
    st.markdown("""
    <div class="gold-card">
        <h3>🏆 Impact</h3>
        <p>Helps business retain customers and reduce revenue loss.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Input Section
left, right = st.columns([1, 1.2])

with left:
    st.markdown('<div class="white-card">', unsafe_allow_html=True)
    st.subheader("🧾 Customer Profile Panel")

    age = st.slider("Customer Age", 18, 100, 30)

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

    st.markdown('</div>', unsafe_allow_html=True)

input_df = pd.DataFrame({
    "age": [age],
    "frequent_flyer": [label_encoders["frequent_flyer"].transform([frequent_flyer])[0]],
    "annual_income_class": [label_encoders["annual_income_class"].transform([annual_income_class])[0]],
    "services_opted": [services_opted],
    "account_synced_to_social_media": [label_encoders["account_synced_to_social_media"].transform([account_synced_to_social_media])[0]],
    "booked_hotel_or_not": [label_encoders["booked_hotel_or_not"].transform([booked_hotel_or_not])[0]]
})

with right:
    st.markdown('<div class="white-card">', unsafe_allow_html=True)
    st.subheader("⚙️ AI Model Input Preview")
    st.write("Selected customer details are encoded into numerical format before prediction.")
    st.dataframe(input_df, use_container_width=True)

    st.markdown("### 🔁 Technical Flow")
    st.markdown("""
    <div class="pipeline">
        User Input → Label Encoding → Random Forest Model → Churn Prediction → Business Recommendation
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# Model Explanation
st.markdown("""
<div class="glass-card">
    <h3>📌 Model Explanation</h3>
    <p>
    This system uses customer travel behavior data to identify whether a customer is likely to churn.
    The Random Forest model analyzes multiple features such as age, frequent flyer status,
    income class, services opted, social media sync, and hotel booking behavior.
    </p>
</div>
""", unsafe_allow_html=True)

# Prediction
if st.button("🚀 Generate AI Churn Intelligence Report", use_container_width=True):

    prediction = model.predict(input_df)[0]
    prediction_proba = model.predict_proba(input_df)[0]

    retention_probability = prediction_proba[0] * 100
    churn_probability = prediction_proba[1] * 100

    st.markdown("---")
    st.subheader("🎯 AI Prediction Result")

    if prediction == 1:
        risk_status = "High Risk"
        result_color = "#dc2626"

        st.markdown("""
        <div class="result-danger">
            ⚠️ HIGH CHURN RISK DETECTED<br>
            Customer is likely to discontinue the travel service.
        </div>
        """, unsafe_allow_html=True)

        insight = "This customer needs immediate retention attention."
        strategy = """
        - Offer personalized travel discounts  
        - Provide loyalty reward points  
        - Send exclusive travel coupons  
        - Contact through email/call follow-up  
        - Improve engagement with customized packages  
        """

    else:
        risk_status = "Low Risk"
        result_color = "#16a34a"

        st.markdown("""
        <div class="result-success">
            ✅ LOW CHURN RISK DETECTED<br>
            Customer is likely to continue using the travel service.
        </div>
        """, unsafe_allow_html=True)

        insight = "This customer appears satisfied and stable."
        strategy = """
        - Maintain quality customer service  
        - Provide premium travel benefits  
        - Encourage repeat bookings  
        - Offer seasonal packages  
        - Continue personalized engagement  
        """

    st.write("")

    m1, m2, m3 = st.columns(3)

    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Retention Probability</h3>
            <h1 style="color:#16a34a;">{retention_probability:.2f}%</h1>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Churn Probability</h3>
            <h1 style="color:#dc2626;">{churn_probability:.2f}%</h1>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Risk Category</h3>
            <h1 style="color:{result_color};">{risk_status}</h1>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📊 Probability Visualization")

    probability_df = pd.DataFrame({
        "Prediction Type": ["Retention", "Churn"],
        "Probability": [retention_probability, churn_probability]
    })

    st.bar_chart(probability_df.set_index("Prediction Type"))

    st.markdown("### 💡 AI Business Recommendation")

    st.markdown(f"""
    <div class="white-card">
        <h3>Business Insight</h3>
        <p><b>{insight}</b></p>

        <h3>Recommended Action Plan</h3>
        <p>{strategy}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🏆 Why This Project Is Useful?")

    st.markdown("""
    <div class="glass-card">
        <p>
        This project helps travel companies identify customers who may leave the service.
        By detecting churn risk early, businesses can take preventive actions such as
        personalized offers, loyalty programs, and better communication.
        This improves customer satisfaction, reduces revenue loss, and supports data-driven decision making.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    ChurnVision AI | Customer Retention Intelligence Dashboard | Streamlit + Random Forest
</div>
""", unsafe_allow_html=True)
