import pandas as pd
import joblib

# Load model and scaler
model = joblib.load("churn_model.pkl")
scaler = joblib.load("scaler.pkl")

def predict_churn(input_data):

    df = pd.DataFrame([input_data])

    # Feature Engineering
    df['AvgChargePerMonth'] = df['TotalCharges'] / (df['tenure'] + 1)

    # One Hot Encoding
    df = pd.get_dummies(df)

    # Align columns with training model
    model_features = model.feature_names_in_

    for col in model_features:
        if col not in df.columns:
            df[col] = 0

    df = df[model_features]

    # Scale numeric columns
    num_cols = ['tenure','MonthlyCharges','TotalCharges','AvgChargePerMonth']
    df[num_cols] = scaler.transform(df[num_cols])

    # ⭐ Get probability
    probability = model.predict_proba(df)[0][1]

    # ⭐ CUSTOM THRESHOLD (Improvement)
    prediction = 1 if probability > 0.4 else 0

    # Result
    result = "⚠️ Customer Will Churn" if prediction == 1 else "✅ Customer Will Stay"

    return result, round(probability * 100, 2)