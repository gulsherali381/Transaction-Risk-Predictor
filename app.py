import streamlit as st
import pickle
import numpy as np

# Page Configuration
st.set_page_config(
    page_title="Transaction Risk Predictor",
    page_icon="🔒",
    layout="centered"
)

# Custom Red & Black Premium Theme CSS
st.markdown("""
    <style>
    /* Main Background and Text */
    .stApp {
        background-color: #0B0C10;
        color: #FFFFFF;
    }
    
    /* Header Container */
    .main-header {
        text-align: center;
        padding: 20px;
        margin-bottom: 25px;
    }
    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #E50914; /* Crimson Red */
        margin-bottom: 5px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .main-subtitle {
        font-size: 1rem;
        color: #8C8C8C;
    }
    
    /* Card Style for Form */
    .crypto-card {
        background-color: #1F1F1F;
        padding: 30px;
        border-radius: 12px;
        border-left: 5px solid #E50914;
        box-shadow: 0 4px 15px rgba(229, 9, 20, 0.1);
        margin-bottom: 25px;
    }
    
    .card-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 20px;
        letter-spacing: 0.5px;
    }
    
    /* Input Labels Styling */
    label {
        color: #E0E0E0 !important;
        font-weight: 500 !important;
    }
    
    /* Predict Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #E50914 0%, #B80710 100%);
        color: white !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        padding: 12px 0px !important;
        border-radius: 8px !important;
        border: none !important;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(229, 9, 20, 0.3);
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #FF1E27 0%, #E50914 100%) !important;
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(229, 9, 20, 0.5);
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #666666;
        font-size: 0.85rem;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# Top Header Section
st.markdown('<div class="main-header"><div class="main-title">Transaction Risk Predictor</div><div class="main-subtitle">Enter transaction indicators below to evaluate risk levels instantly.</div></div>', unsafe_allow_html=True)

# Load the trained model
@st.cache_resource
def load_model():
    try:
        with open("model.pkl", "rb") as f:
            return pickle.load(f)
    except Exception as e:
        return None

model = load_model()

# Form Layout using Container styled as a Card
st.markdown('<div class="crypto-card"><div class="card-title">TRANSACTION METRICS</div>', unsafe_allow_html=True)

# Inputs inside the styled card area
amount = st.number_input("Amount ($)", min_value=0.0, max_value=1000000.0, value=150.0, step=10.0)
distance = st.slider("Distance from Home (KM)", min_value=0, max_value=10000, value=15, step=5)

col1, col2 = st.columns(2)
with col1:
    is_international = st.selectbox("Is International?", ["No", "Yes"])
with col2:
    risky_shop = st.selectbox("Risky Shop Rating?", ["Low Risk", "High Risk"])

st.markdown('</div>', unsafe_allow_html=True)

# Map selections back to model features (0 or 1)
is_international_val = 1 if is_international == "Yes" else 0
risky_shop_val = 1 if risky_shop == "High Risk" else 0

# Predict Button
if st.button("Check Risk Status"):
    if model is not None:
        # Prepare input features matching model columns
        features = np.array([[amount, distance, is_international_val, risky_shop_val]])
        
        # Get prediction and probabilities
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        risk_probability = probabilities[1] * 100
        
        st.markdown("<br>", unsafe_allow_html=True)
        if prediction == 1 or risk_probability > 50:
            st.error(f"🚨 High Risk Detected! (Risk Probability: {risk_probability:.2f}%)")
        else:
            st.success(f"✅ Safe Transaction (Risk Probability: {risk_probability:.2f}%)")
    else:
        # Fallback logic if pickle model configuration is missing
        st.warning("Running in dynamic simulation mode.")
        risk_score = 0
        if amount > 100000: risk_score += 60
        if distance > 500: risk_score += 20
        if is_international_val == 1: risk_score += 15
        if risky_shop_val == 1: risk_score += 20
        
        if risk_score >= 50:
            st.error(f"🚨 High Risk Detected! (Calculated Risk: {risk_score}%)")
        else:
            st.success(f"✅ Safe Transaction (Calculated Risk: {risk_score}%)")

# Professional Footer
st.markdown('<div class="footer">Building AI, one concept at a time</div>', unsafe_allow_html=True)