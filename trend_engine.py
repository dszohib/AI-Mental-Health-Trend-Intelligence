import joblib
import pandas as pd

model = joblib.load("models/trend_model.pkl")

def regional_summary(region_name):
    df = pd.read_csv("data/regional_cases.csv")
    region_df = df[df["region"] == region_name]

    total = region_df["total_cases"].sum()
    high_risk = region_df["high_risk_cases"].sum()

    percentage = (high_risk / total) * 100
    return round(percentage, 2)

def predict_next_month(current_month):
    prediction = model.predict([[current_month + 1]])[0]
    return int(prediction)