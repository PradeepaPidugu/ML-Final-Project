import streamlit as st
import pandas as pd
import joblib

# Load saved model
model = joblib.load("disaster_model.joblib")

st.title("Disaster Severity Prediction System")

st.write("Predict whether a disaster is Major or Non-Major")

disaster_type = st.selectbox(
    "Disaster Type",
    ["Flood", "Earthquake", "Wildfire", "Hurricane", "Drought"]
)

location = st.text_input("Location")

latitude = st.number_input("Latitude", value=17.4)

longitude = st.number_input("Longitude", value=78.5)

severity_level = st.number_input("Severity Level", 1, 10, 7)

affected_population = st.number_input(
    "Affected Population", min_value=0, value=50000
)

economic_loss = st.number_input(
    "Economic Loss (USD)", min_value=0.0, value=1000000.0
)

response_time = st.number_input(
    "Response Time (Hours)", min_value=0.0, value=12.0
)

infrastructure_damage = st.number_input(
    "Infrastructure Damage Index", 0.0, 1.0, 0.5
)

aid_provided = st.selectbox("Aid Provided", ["Yes", "No"])

event_month = st.number_input("Event Month", 1, 12, 6)

event_year = st.number_input("Event Year", 2000, 2035, 2026)

if st.button("Predict"):

    input_data = pd.DataFrame([{
        "disaster_type": disaster_type,
        "location": location,
        "latitude": latitude,
        "longitude": longitude,
        "severity_level": severity_level,
        "affected_population": affected_population,
        "estimated_economic_loss_usd": economic_loss,
        "response_time_hours": response_time,
        "infrastructure_damage_index": infrastructure_damage,
        "aid_provided": aid_provided,
        "event_month": event_month,
        "event_year": event_year
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("Major Disaster")
    else:
        st.success("Non-Major Disaster")