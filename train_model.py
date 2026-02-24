import pandas as pd
import joblib
import os

from sklearn.linear_model import LinearRegression

os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/regional_cases.csv")

# Aggregate monthly totals
monthly = df.groupby("month")["total_cases"].sum().reset_index()

X = monthly[["month"]]
y = monthly["total_cases"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "models/trend_model.pkl")

print("Trend model trained.")