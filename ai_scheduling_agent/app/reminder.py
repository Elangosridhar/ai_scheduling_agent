# app/reminder.py
import pandas as pd
import os
from tools import send_sms

APPOINTMENTS_FILE = "app/data/appointments.xlsx"

def send_reminders():
    if not os.path.exists(APPOINTMENTS_FILE):
        print("No appointments found.")
        return

    df = pd.read_excel(APPOINTMENTS_FILE)
    for idx, row in df.iterrows():
        if row["status"] != "Booked":
            continue

        stage = row["reminder_stage"]

        if stage == 0:  # First reminder
            send_sms(row["patient_id"], f"Reminder: Appointment with {row['doctor']} on {row['date']} at {row['start']}")
            df.at[idx, "reminder_stage"] = 1

        elif stage == 1:  # Second reminder: form check
            msg = "Please confirm if you have filled the intake form."
            send_sms(row["patient_id"], msg)
            df.at[idx, "reminder_stage"] = 2

        elif stage == 2:  # Third reminder: confirm/cancel
            msg = "Please confirm your visit. Reply YES to confirm or NO to cancel."
            send_sms(row["patient_id"], msg)
            df.at[idx, "reminder_stage"] = 3

    df.to_excel(APPOINTMENTS_FILE, index=False)
    print("Reminders updated.")
