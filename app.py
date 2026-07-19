import streamlit as st
import pandas as pd
import joblib

# ===============================
# Page Configuration
# ===============================
st.set_page_config(
    page_title="Bank Customer Churn Prediction",
    page_icon="🏦",
    layout="centered"
)

# ===============================
# Load Model
# ===============================
model = joblib.load("best_xgboost_model.pkl")

# ===============================
# Custom CSS — dark, glowing, animated banking theme
# ===============================
st.markdown("""
<style>
    /* Animated dark gradient canvas — no white anywhere */
    .stApp {
        background: linear-gradient(125deg, #1b120a 0%, #26190f 25%, #0f2420 55%, #17140f 80%, #1b120a 100%);
        background-size: 300% 300%;
        animation: bgFlow 18s ease-in-out infinite;
    }

    @keyframes bgFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .main { background: transparent; }

    .block-container {
        max-width: 780px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }

    @keyframes shine {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    @keyframes floatUp {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
    }

    @keyframes glowPulse {
        0%, 100% { box-shadow: 0 0 20px rgba(47, 168, 150, 0.15), 0 0 0px rgba(198, 138, 63, 0); }
        50% { box-shadow: 0 0 32px rgba(47, 168, 150, 0.3), 0 0 18px rgba(198, 138, 63, 0.15); }
    }

    @keyframes fadeSlideIn {
        0% { opacity: 0; transform: translateY(14px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    /* Headline — glowing brown-to-teal shine, floating */
    h1 {
        font-weight: 800 !important;
        font-size: 2.6rem !important;
        text-align: center;
        margin-bottom: 0.3rem !important;
        background: linear-gradient(120deg, #d99a52 0%, #3fcbb0 45%, #d99a52 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3.5s ease-in-out infinite, floatUp 5s ease-in-out infinite;
        filter: drop-shadow(0 0 18px rgba(63, 203, 176, 0.25));
    }

    .subtitle {
        text-align: center;
        color: #b8a996;
        font-size: 1.05rem;
        margin-bottom: 2rem;
        opacity: 0.9;
    }

    h2 {
        color: #f0e4d4 !important;
        font-weight: 700 !important;
        font-size: 1.3rem !important;
        margin: 0 0 1rem 0 !important;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    h3 {
        color: #f0e4d4 !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }

    p, span, label, .stMarkdown { color: #d9cbb8; }

    /* Question sections - clean, no cards */
    .question-section {
        margin-bottom: 2.5rem;
        padding: 0.5rem 0;
    }

    .question-section h2 {
        color: #f0e4d4 !important;
        font-weight: 700 !important;
        font-size: 1.3rem !important;
        margin: 0 0 1.5rem 0 !important;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        border-bottom: 2px solid rgba(217, 154, 82, 0.2);
        padding-bottom: 0.7rem;
    }

    /* Button — glowing brown-teal shine with pulse */
    .stButton>button {
        width: 100%;
        height: 54px;
        font-size: 18px;
        font-weight: 700;
        border-radius: 12px;
        background: linear-gradient(120deg, #a86a2e 0%, #2fa896 50%, #a86a2e 100%);
        background-size: 200% 200%;
        animation: shine 3s ease-in-out infinite, glowPulse 2.5s ease-in-out infinite;
        color: #fff6ea;
        border: none;
        letter-spacing: 0.6px;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        transform: scale(1.02) translateY(-2px);
        filter: brightness(1.1);
    }

    /* Result cards */
    .result-card {
        padding: 24px;
        border-radius: 14px;
        text-align: center;
        font-size: 1.15rem;
        font-weight: 700;
        margin: 1rem 0;
        border: 1px solid rgba(217, 154, 82, 0.25);
        animation: fadeSlideIn 0.5s ease-out;
        transition: all 0.3s ease;
    }

    .result-card:hover {
        transform: scale(1.01);
    }

    .result-success {
        background: linear-gradient(135deg, rgba(47, 168, 150, 0.22) 0%, rgba(47, 168, 150, 0.08) 100%);
        border-left: 5px solid #3fcbb0;
        color: #bdeee2;
        box-shadow: 0 0 24px rgba(63, 203, 176, 0.15);
    }

    .result-success:hover {
        box-shadow: 0 0 32px rgba(63, 203, 176, 0.25);
    }

    .result-danger {
        background: linear-gradient(135deg, rgba(168, 106, 46, 0.28) 0%, rgba(168, 106, 46, 0.1) 100%);
        border-left: 5px solid #d99a52;
        color: #f2d9b8;
        box-shadow: 0 0 24px rgba(217, 154, 82, 0.15);
    }

    .result-danger:hover {
        box-shadow: 0 0 32px rgba(217, 154, 82, 0.25);
    }

    /* Results container */
    .results-container {
        padding: 1rem 0;
        margin-bottom: 1.4rem;
    }

    /* Metric cards */
    .metric-card {
        background: rgba(30, 22, 14, 0.55);
        backdrop-filter: blur(10px);
        padding: 1.15rem;
        border-radius: 14px;
        border: 1px solid rgba(217, 154, 82, 0.2);
        text-align: center;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
    }

    .metric-card:hover {
        border-color: rgba(63, 203, 176, 0.6);
        box-shadow: 0 8px 30px rgba(63, 203, 176, 0.2);
        transform: translateY(-5px) scale(1.02);
        background: rgba(40, 32, 24, 0.7);
    }

    .metric-label {
        margin: 0;
        font-size: 0.85rem;
        color: #b8a996;
        font-weight: 600;
    }

    .metric-value {
        margin: 0.4rem 0 0 0;
        font-size: 1.8rem;
        font-weight: 800;
        background: linear-gradient(120deg, #d99a52, #3fcbb0);
        background-size: 200% 200%;
        animation: shine 4s ease-in-out infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* Risk badges */
    .risk-badge {
        display: inline-block;
        padding: 7px 22px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 0.95rem;
        letter-spacing: 0.6px;
        transition: all 0.3s ease;
    }

    .risk-badge:hover {
        transform: scale(1.05);
    }

    .risk-low { background: rgba(63, 203, 176, 0.18); color: #bdeee2; border: 1.5px solid #3fcbb0; box-shadow: 0 0 14px rgba(63, 203, 176, 0.25); }
    .risk-medium { background: rgba(217, 168, 82, 0.18); color: #f2e0b8; border: 1.5px solid #d9a852; box-shadow: 0 0 14px rgba(217, 168, 82, 0.2); }
    .risk-high { background: rgba(217, 106, 82, 0.18); color: #f2c4b8; border: 1.5px solid #d96a52; box-shadow: 0 0 14px rgba(217, 106, 82, 0.25); }

    /* Progress bar with shine */
    .progress-container {
        width: 100%;
        height: 11px;
        background: rgba(217, 154, 82, 0.12);
        border-radius: 20px;
        overflow: hidden;
        margin: 0.8rem 0 0.3rem 0;
        box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.3);
    }

    .progress-bar {
        height: 100%;
        background: linear-gradient(90deg, #3fcbb0, #d9a852, #d96a2e);
        background-size: 200% 100%;
        animation: progressShine 2.5s ease-in-out infinite;
        border-radius: 20px;
        transition: width 0.8s ease;
        box-shadow: 0 0 12px rgba(63, 203, 176, 0.4);
    }

    @keyframes progressShine {
        0% { background-position: 0% 0%; }
        50% { background-position: 100% 0%; }
        100% { background-position: 0% 0%; }
    }

    /* Inputs */
    .stSlider > div > div > div > div { background: linear-gradient(120deg, #d99a52, #3fcbb0) !important; }

    .stSlider [data-baseweb="slider"] div[role="slider"] {
        box-shadow: 0 0 10px rgba(63, 203, 176, 0.6) !important;
    }

    .stSelectbox > div > div,
    .stNumberInput > div > div > input {
        background: rgba(30, 22, 14, 0.6) !important;
        color: #f0e4d4 !important;
        border-radius: 10px !important;
        border: 1.5px solid rgba(217, 154, 82, 0.3) !important;
        transition: all 0.3s ease !important;
    }

    .stSelectbox > div > div:focus-within,
    .stNumberInput > div > div > input:focus {
        border-color: #3fcbb0 !important;
        box-shadow: 0 0 0 3px rgba(63, 203, 176, 0.2) !important;
    }

    .stRadio > div { gap: 1.2rem; }

    .stRadio > div > label {
        padding: 6px 14px;
        border-radius: 10px;
        transition: all 0.3s ease;
        color: #d9cbb8 !important;
    }

    .stRadio > div > label:hover {
        background: rgba(63, 203, 176, 0.1);
    }

    /* Divider with shine */
    hr {
        margin: 1.6rem 0 !important;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #3fcbb0, #d99a52, #3fcbb0, transparent);
        background-size: 200% 100%;
        animation: shine 3s ease-in-out infinite;
    }
</style>
""", unsafe_allow_html=True)

# ===============================
# Title
# ===============================
st.markdown("<h1>🏦 Bank Customer Churn Prediction</h1>", unsafe_allow_html=True)
st.markdown("""
<p class="subtitle">Predict whether a customer is likely to leave the bank using an XGBoost model.</p>
""", unsafe_allow_html=True)

# ===============================
# Personal Details
# ===============================
st.markdown('<div class="question-section">', unsafe_allow_html=True)
st.markdown("<h2>👤 Personal Details</h2>", unsafe_allow_html=True)

credit_score = st.slider(
    "💳 Credit Score", 300, 900, 650,
    help="Credit score of the customer (300-900)"
)

age = st.slider(
    "🎂 Age", 18, 100, 35,
    help="Age of the customer in years"
)

gender = st.radio(
    "👤 Gender", ["Female", "Male"],
    help="Customer's gender"
)

country = st.selectbox(
    "🌍 Country", ["France", "Germany", "Spain"],
    help="Customer's country of residence"
)

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Account Details
# ===============================
st.markdown('<div class="question-section">', unsafe_allow_html=True)
st.markdown("<h2>💼 Account Details</h2>", unsafe_allow_html=True)

tenure = st.slider(
    "📅 Tenure (Years)", 0, 10, 5,
    help="Number of years the customer has been with the bank"
)

balance = st.number_input(
    "💰 Balance ($)", min_value=0.0, value=50000.0, step=1000.0,
    help="Current account balance in dollars"
)

salary = st.number_input(
    "💵 Estimated Salary ($)", min_value=0.0, value=50000.0, step=1000.0,
    help="Estimated annual salary in dollars"
)

products = st.selectbox(
    "📦 Number of Products", [1, 2, 3, 4],
    help="Number of bank products the customer uses"
)

card = st.radio(
    "💳 Has Credit Card?", ["Yes", "No"],
    help="Whether the customer has a credit card"
)

active = st.radio(
    "✅ Active Member?", ["Yes", "No"],
    help="Whether the customer is an active member"
)

st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Encoding
# ===============================
gender_encoded = 1 if gender == "Male" else 0
has_card = 1 if card == "Yes" else 0
active_member = 1 if active == "Yes" else 0
geo_germany = 1 if country == "Germany" else 0
geo_spain = 1 if country == "Spain" else 0

input_data = pd.DataFrame({
    "CreditScore": [credit_score],
    "Gender": [gender_encoded],
    "Age": [age],
    "Tenure": [tenure],
    "Balance": [balance],
    "NumOfProducts": [products],
    "HasCrCard": [has_card],
    "IsActiveMember": [active_member],
    "EstimatedSalary": [salary],
    "Geography_Germany": [geo_germany],
    "Geography_Spain": [geo_spain]
})

# ===============================
# Predict Button
# ===============================
st.markdown('<div class="question-section">', unsafe_allow_html=True)
predict_clicked = st.button("🔮 Predict Churn", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ===============================
# Results
# ===============================
if predict_clicked:

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.markdown('<div class="results-container">', unsafe_allow_html=True)
    st.markdown("<h2>📊 Prediction Result</h2>", unsafe_allow_html=True)

    if prediction == 1:
        st.markdown("""
        <div class="result-card result-danger">
            ⚠️ This customer is <strong>likely to leave</strong> the bank.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="result-card result-success">
            ✅ This customer is <strong>likely to stay</strong> with the bank.
        </div>
        """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">🎯 Churn Probability</p>
            <p class="metric-value">{probability*100:.2f}%</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        if probability < 0.30:
            risk_class, risk_text = "risk-low", "🟢 LOW"
        elif probability < 0.70:
            risk_class, risk_text = "risk-medium", "🟡 MEDIUM"
        else:
            risk_class, risk_text = "risk-high", "🔴 HIGH"

        st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">⚠️ Risk Level</p>
            <div style="margin-top: 0.5rem;">
                <span class="risk-badge {risk_class}">{risk_text}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <p class="metric-label">📈 Confidence</p>
            <p class="metric-value">{(1 - abs(probability - 0.5) * 2) * 100:.1f}%</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<p style='font-weight: 600; color: #d99a52; margin-top: 1.5rem;'>📊 Churn Probability Distribution</p>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="progress-container">
        <div class="progress-bar" style="width: {probability*100}%;"></div>
    </div>
    <div style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #b8a996;">
        <span>0% (Stay)</span>
        <span style="font-weight: 700; color: #d99a52;">{probability*100:.1f}%</span>
        <span>100% (Churn)</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)