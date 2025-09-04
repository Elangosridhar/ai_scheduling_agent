import streamlit as st
import pandas as pd
from scheduling import classify_patient, find_and_book_slot
from tools import send_confirmation_email
from reminder import send_reminders

# Page config
st.set_page_config(page_title="AI Scheduling Agent", layout="centered")

# Inject custom CSS for classical theme
st.markdown(
    """
    <style>
    /* Fonts and colors */
    @import url('https://fonts.googleapis.com/css2?family=Merriweather&family=Open+Sans&display=swap');

    .main {
        background-color: #fdf6e3;  /* cream */
        color: #002b36;  /* dark navy */
        font-family: 'Merriweather', serif;
    }
    h1, h2, h3, h4 {
        color: #b58900;  /* gold */
        font-family: 'Merriweather', serif;
    }
    .stButton>button {
        background-color: #b58900;
        color: #002b36;
        font-weight: 600;
        border-radius: 8px;
        padding: 0.5em 1.5em;
        border: none;
        transition: background-color 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #f2c94c;
        color: #002b36;
    }
    .stTextInput>div>div>input, .stDateInput>div>div>input, .stSelectbox>div>div>select {
        border: 2px solid #b58900;
        border-radius: 6px;
        padding: 0.4em;
        font-family: 'Open Sans', sans-serif;
        color: #002b36;
        background-color: #fff8dc;
    }
    .stTextInput>label, .stDateInput>label, .stSelectbox>label {
        font-weight: 600;
        color: #b58900;
    }
    .stAlert {
        border-radius: 8px;
        font-family: 'Open Sans', sans-serif;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🩺 AI Scheduling Agent Demo")

# Load patients data
patients = pd.read_csv("app/data/patients.csv")

with st.form("appointment_form"):
    st.header("Patient Information")

    # Use columns for better layout
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name", max_chars=50, placeholder="John Doe")
        dob = st.date_input("Date of Birth", help="Select your birth date")
        location = st.text_input("Location (City/Hospital)", placeholder="CMC Hospital")
    with col2:
        doctor = st.selectbox(
            "Choose Doctor",
            ["Dr. A", "Dr. B", "Dr. C"],
            help="Select your preferred doctor"
        )
        date = st.date_input("Preferred Appointment Date", help="Select your preferred appointment date")
        insurance = st.text_input("Insurance Info (Carrier, Member ID, Group)", placeholder="lic, 123456, G789")

    submitted = st.form_submit_button("📅 Book Appointment")

if submitted:
    # Convert dates to consistent string format
    dob_str = dob.strftime("%Y-%m-%d")
    date_str = date.strftime("%Y-%m-%d")

    # Classify patient
    patient_info = classify_patient(patients, name, dob_str)
    st.markdown(f"### Patient Type: **{patient_info['status'].capitalize()}**")

    duration = 60 if patient_info["status"] == "new" else 30

    # Try booking
    booked = find_and_book_slot(
        doctor, date_str, duration,
        patient_info["patient"].get("patient_id", name),  # fallback to name
        name, dob_str, location, insurance
    )

    if booked:
        st.success(
            f"✅ Appointment booked on **{booked['date']}** at **{booked['start']}** with **{booked['doctor']}**"
        )

        # Send email confirmation
        if patient_info["patient"].get("email"):
            send_confirmation_email(
                patient_info["patient"]["email"],
                patient_info["patient"].get("name", name),
                booked
            )
            st.info("📧 Confirmation email sent (or simulated).")
    else:
        st.error("❌ Sorry, no available slots for the selected date and doctor.")

st.markdown("---")
st.header("🔔 Admin Controls")
if st.button("Send Reminders"):
    send_reminders()
    st.success("Reminders sent (simulated in outbox).")
