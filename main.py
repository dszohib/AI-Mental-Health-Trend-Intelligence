from fastapi import FastAPI
from pydantic import BaseModel

from trend_engine import regional_summary, predict_next_month

app = FastAPI(title="Mental Health Trend Intelligence Platform")

class TrendInput(BaseModel):
    region: str
    current_month: int

@app.post("/region-analysis")
def analyze(data: TrendInput):
    percentage = regional_summary(data.region)
    prediction = predict_next_month(data.current_month)

    return {
        "region": data.region,
        "current_high_risk_percentage": percentage,
        "predicted_next_month_cases": prediction
    }