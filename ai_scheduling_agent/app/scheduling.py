# app/scheduling.py
import pandas as pd
import os

APPOINTMENTS_FILE = "app/data/appointments.xlsx"

def classify_patient(patients, name, dob):
    match = patients[(patients["name"] == name) & (patients["dob"] == dob)]
    if not match.empty:
        return {"status": "returning", "patient": match.iloc[0].to_dict()}
    else:
        return {"status": "new", "patient": {"name": name, "dob": dob}}

def find_and_book_slot(doctor, date, duration, patient_id, name, dob, location, insurance):
    df = pd.read_excel("app/data/doctor_schedules.xlsx")
    available = df[(df["doctor"] == doctor) & (df["date"] == date) & (df["available"] == True)]
    if available.empty:
        return None

    slot = available.iloc[0]
    df.loc[slot.name, "available"] = False
    df.loc[slot.name, "patient_id"] = patient_id
    df.to_excel("app/data/doctor_schedules.xlsx", index=False)

    # save appointment
    appointment = {
        "patient_id": patient_id,
        "name": name,
        "dob": dob,
        "doctor": doctor,
        "date": date,
        "start": slot["start"],
        "end": slot["end"],
        "location": location,
        "insurance": insurance,
        "status": "Booked",
        "form_filled": False,
        "confirmed": False,
        "reminder_stage": 0
    }

    if os.path.exists(APPOINTMENTS_FILE):
        app_df = pd.read_excel(APPOINTMENTS_FILE)
        app_df = pd.concat([app_df, pd.DataFrame([appointment])], ignore_index=True)
    else:
        app_df = pd.DataFrame([appointment])
    app_df.to_excel(APPOINTMENTS_FILE, index=False)

    return slot.to_dict()
