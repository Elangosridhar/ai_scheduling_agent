# app/synth/generate_schedule.py
import pandas as pd
import random
from datetime import datetime, timedelta
import os

os.makedirs("app/data", exist_ok=True)

doctors = ["Dr. A", "Dr. B", "Dr. C"]
time_slots = [("09:00", "09:30"), ("09:30", "10:00"),
              ("10:00", "10:30"), ("10:30", "11:00"),
              ("11:00", "11:30"), ("11:30", "12:00"),
              ("14:00", "14:30"), ("14:30", "15:00"),
              ("15:00", "15:30"), ("15:30", "16:00")]

rows = []
today = datetime.today()

# Generate schedules for the next 14 days
for d in range(30):
    day = today + timedelta(days=d)
    date_str = day.strftime("%Y-%m-%d")

    for doctor in doctors:
        for start, end in time_slots:
            rows.append({
                "doctor": doctor,
                "date": date_str,
                "start": start,
                "end": end,
                "available": random.choice([True, True, False]),  # mostly available
                "patient_id": ""
            })

df = pd.DataFrame(rows)
df.to_excel("app/data/doctor_schedules.xlsx", index=False)
print("✅ doctor_schedules.xlsx created with 4 days of slots")
