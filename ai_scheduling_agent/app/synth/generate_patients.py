# generate_patients.py
import pandas as pd
from faker import Faker
import random

fake = Faker()

def gen_patient(i):
    dob = fake.date_of_birth(minimum_age=1, maximum_age=90).isoformat()
    member_id = f"MBR{1000+i}" if random.random() < 0.7 else ""
    return {
        "patient_id": f"P{i+1:03d}",
        "name": fake.name(),
        "dob": dob,
        "member_id": member_id,
        "email": fake.email(),
        "phone": fake.phone_number()
    }

rows = [gen_patient(i) for i in range(50)]
pd.DataFrame(rows).to_csv("app/data/patients.csv", index=False)
print("patients.csv created!")
