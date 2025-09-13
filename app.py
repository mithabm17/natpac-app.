import streamlit as st
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

# -------------------------------
# Google Sheets Authentication
# -------------------------------
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]

# Load credentials from Streamlit secrets
creds_dict = st.secrets["gcp_service_account"]
creds = ServiceAccountCredentials.from_json_keyfile_dict(dict(creds_dict), scope)

# Authorize client
client = gspread.authorize(creds)

# -------------------------------
# Connect to your Google Sheet
# -------------------------------
SHEET_NAME = "natpac_trips"   # 🔹 Make sure this matches your Google Sheet name
sheet = client.open(SHEET_NAME).sheet1

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🚘 NATPAC Travel Data Capture App")

st.write("Fill the form below to record your travel details:")

# Trip form
with st.form("trip_form"):
    trip_number = st.text_input("Trip Number")
    origin = st.text_input("Origin")
    destination = st.text_input("Destination")
    mode = st.selectbox("Mode of Transport", ["Car", "Bus", "Train", "Bike", "Walk", "Other"])
    time = st.time_input("Start Time")
    travellers = st.number_input("Number of Travellers", min_value=1, step=1)

    submit = st.form_submit_button("Submit Trip")

# -------------------------------
# Save Data
# -------------------------------
if submit:
    row = [trip_number, origin, destination, mode, str(time), travellers]
    sheet.append_row(row)
    st.success("✅ Trip data saved successfully!")

# -------------------------------
# Display Data
# -------------------------------
if st.checkbox("Show All Trips"):
    data = sheet.get_all_records()
    df = pd.DataFrame(data)
    st.dataframe(df)