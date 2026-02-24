import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

regions = ["North Zone", "South Zone", "East Zone", "West Zone"]
age_groups = ["Youth", "Adult", "Senior"]

data = []

for month in range(1, 13):
    for region in regions:
        for age in age_groups:
            total_cases = random.randint(200, 600)

            if month in [3, 4, 10]:  # exam / seasonal spikes
                total_cases += random.randint(100, 200)

            high_risk_cases = int(total_cases * random.uniform(0.15, 0.35))

            data.append([
                month,
                region,
                age,
                total_cases,
                high_risk_cases
            ])

df = pd.DataFrame(data, columns=[
    "month",
    "region",
    "age_group",
    "total_cases",
    "high_risk_cases"
])

df.to_csv("data/regional_cases.csv", index=False)

print("Regional dataset generated.")