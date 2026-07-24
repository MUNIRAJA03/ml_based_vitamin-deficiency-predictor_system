import streamlit as st
import requests

st.set_page_config(page_title="Vitamin Deficiency Prediction", page_icon="🩺")

st.title("🩺 Vitamin Deficiency Prediction")

st.subheader("Enter Patient Details")

# Basic Information
age = st.number_input("Age", min_value=0, max_value=120, value=25)
gender = st.selectbox("Gender", [0, 1],format_func=lambda x: "Male" if x == 1 else "Female")
bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=22.5)

# Lifestyle
smoking_status = st.selectbox("Smoking Status", ["Never", "Former", "Current"])
alcohol_consumption = st.selectbox("Alcohol Consumption", [ "Low", "Moderate", "Heavy"])
exercise_level = st.selectbox("Exercise Level", ['Active', 'Light', 'Moderate', 'Sedentary'])

diet_type = st.selectbox("Diet Type", ['Vegetarian', 'Omnivore', 'Pescatarian', 'Vegan'])
sun_exposure = st.selectbox("Sun Exposure", ["Low", "Moderate", "High"])
income_level = st.selectbox("Income Level", ["Low", "Middle", "High"])
latitude_region = st.selectbox("Latitude Region", ["Low","Mid","High"])

st.subheader("Vitamin Intake")

vitamin_a_percent_rda = st.number_input("Vitamin A (% RDA)", value=100.0)
vitamin_c_percent_rda = st.number_input("Vitamin C (% RDA)", value=100.0)
vitamin_d_percent_rda = st.number_input("Vitamin D (% RDA)", value=100.0)
vitamin_e_percent_rda = st.number_input("Vitamin E (% RDA)", value=100.0)
vitamin_b12_percent_rda = st.number_input("Vitamin B12 (% RDA)", value=100.0)
folate_percent_rda = st.number_input("Folate (% RDA)", value=100.0)
calcium_percent_rda = st.number_input("Calcium (% RDA)", value=100.0)
iron_percent_rda = st.number_input("Iron (% RDA)", value=100.0)

st.subheader("Blood Test Results")

hemoglobin_g_dl = st.number_input("Hemoglobin (g/dL)", value=13.5)
serum_vitamin_d_ng_ml = st.number_input("Serum Vitamin D (ng/mL)", value=30.0)
serum_vitamin_b12_pg_ml = st.number_input("Serum Vitamin B12 (pg/mL)", value=400.0)
serum_folate_ng_ml = st.number_input("Serum Folate (ng/mL)", value=8.0)

st.subheader("Symptoms")

has_night_blindness = st.selectbox("Night Blindness", [0, 1])
has_fatigue = st.selectbox("Fatigue", [0, 1])
has_bleeding_gums = st.selectbox("Bleeding Gums", [0, 1])
has_bone_pain = st.selectbox("Bone Pain", [0, 1])
has_muscle_weakness = st.selectbox("Muscle Weakness", [0, 1])
has_numbness_tingling = st.selectbox("Numbness/Tingling", [0, 1])
has_memory_problems = st.selectbox("Memory Problems", [0, 1])
has_pale_skin = st.selectbox("Pale Skin", [0, 1])

if st.button("Predict Disease"):

    data = {
        "age": age,
        "gender": gender,
        "bmi": bmi,
        "smoking_status": smoking_status,
        "alcohol_consumption": alcohol_consumption,
        "exercise_level": exercise_level,
        "diet_type": diet_type,
        "sun_exposure": sun_exposure,
        "income_level": income_level,
        "latitude_region": latitude_region,
        "vitamin_a_percent_rda": vitamin_a_percent_rda,
        "vitamin_c_percent_rda": vitamin_c_percent_rda,
        "vitamin_d_percent_rda": vitamin_d_percent_rda,
        "vitamin_e_percent_rda": vitamin_e_percent_rda,
        "vitamin_b12_percent_rda": vitamin_b12_percent_rda,
        "folate_percent_rda": folate_percent_rda,
        "calcium_percent_rda": calcium_percent_rda,
        "iron_percent_rda": iron_percent_rda,
        "hemoglobin_g_dl": hemoglobin_g_dl,
        "serum_vitamin_d_ng_ml": serum_vitamin_d_ng_ml,
        "serum_vitamin_b12_pg_ml": serum_vitamin_b12_pg_ml,
        "serum_folate_ng_ml": serum_folate_ng_ml,
        "has_night_blindness": has_night_blindness,
        "has_fatigue": has_fatigue,
        "has_bleeding_gums": has_bleeding_gums,
        "has_bone_pain": has_bone_pain,
        "has_muscle_weakness": has_muscle_weakness,
        "has_numbness_tingling": has_numbness_tingling,
        "has_memory_problems": has_memory_problems,
        "has_pale_skin": has_pale_skin
    }

    url = "http://127.0.0.1:8000/predict"

    try:
        response = requests.post(url, json=data)

        if response.status_code == 200:
            result = response.json()

            prediction = result["prediction"]

            st.success(f"🩺 Predicted Disease: **{prediction}**")
            result = response.json()
            st.write("predicted",prediction)

            

        else:
            st.error(f"API Error ({response.status_code})")
            st.json(response.json())

    except Exception as e:
        st.error(f"Connection Error: {e}")