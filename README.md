# 🗺 AI Mental Health Trend Intelligence Platform
### Regional Risk Analytics for Public Health Policy

An AI-powered analytics platform that identifies mental health risk trends across regions, age groups, and time periods.

Designed for:
- Ministries of Health
- State Health Departments
- National Mental Health Programs
- WHO-style policy organizations

---

## 🚀 Key Capabilities

### 1️⃣ Regional Risk Monitoring
Tracks high-risk case percentage by region.

### 2️⃣ Seasonal Trend Detection
Identifies distress spikes during exam seasons, economic downturns, etc.

### 3️⃣ Demographic Analysis
Compares:
- Youth (15–25)
- Adults (26–50)
- Seniors (50+)

### 4️⃣ Risk Forecasting
Predicts next-month case growth.

### 5️⃣ Executive Dashboard
- Regional comparison
- Growth trend graph
- Risk heat indicators
- Policy insight metrics

---

## 🏗 Architecture

Regional Case Data  
↓  
Trend Modeling  
↓  
Risk Aggregation  
↓  
Forecast Engine  
↓  
Executive Dashboard  

---

## ⚙ Installation

```bash
python -m venv venv
```

Activate:

Windows:
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔄 Run System

### Step 1 – Generate Dataset
```bash
python generate_dataset.py
```

### Step 2 – Train Forecast Model
```bash
python train_model.py
```

### Step 3 – Start API
```bash
uvicorn main:app --reload
```

### Step 4 – Launch Dashboard
```bash
streamlit run dashboard.py
```

---

## 📊 Example Output

```json
{
  "region": "North Zone",
  "current_high_risk_percentage": 28.5,
  "predicted_next_month_growth": 6.2
}
```

---

## 💼 Deployment Value

- Identifies crisis hotspots early
- Supports funding allocation decisions
- Enables evidence-based policy planning
- Tracks mental health impact of external events

---

## ⚠ Disclaimer
Prototype for policy modeling purposes only.

---

## 👤 Author
Zohib Khan  
# AI-Mental-Health-Trend-Intelligence
