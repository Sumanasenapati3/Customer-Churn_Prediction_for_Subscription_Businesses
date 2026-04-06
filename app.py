import streamlit as st
from predict import predict_churn

st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

st.title("📊 Customer Churn Prediction System")

st.markdown("### Enter Customer Details")

tenure = st.slider("Tenure (Months)", 1, 72, 12)

# ⭐ PURE TYPING BOX
monthly_charges = st.text_input("Monthly Charges (Type Amount)", "500")
total_charges = st.text_input("Total Charges (Type Amount)", "2000")

contract = st.radio(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

internet = st.radio(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

payment_option = st.radio(
    "Payment Method",
    ["Online Bank Payment", "Cheque by Post", "Direct Bank Transfer", "Card Payment"]
)

# Map to dataset values
payment_map = {
    "Online Bank Payment": "Electronic check",
    "Cheque by Post": "Mailed check",
    "Direct Bank Transfer": "Bank transfer",
    "Card Payment": "Credit card"
}

payment = payment_map[payment_option]

if st.button("🔍 Predict Churn"):

    # ⭐ VALIDATION BLOCK (VERY IMPORTANT)
    try:
        monthly_charges = float(monthly_charges)
        total_charges = float(total_charges)
    except:
        st.error("❌ Please enter valid numeric values for charges")
        st.stop()

    input_data = {
        "tenure": tenure,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges,
        "Contract": contract,
        "InternetService": internet,
        "PaymentMethod": payment
    }

    result, prob = predict_churn(input_data)

    if "Churn" in result:
        st.error(result)
    else:
        st.success(result)

    st.info(f"Churn Probability: {prob}%")