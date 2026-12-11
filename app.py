import streamlit as st
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# ---------------- MEMORY STORAGE ----------------
patients = []
appointments = []

# ---------------- AI MODEL ----------------
def build_and_train_model():
    # 6 symptoms (better than 3)
    X = np.array([
        [1,1,0,1,1,0],  # Flu
        [1,0,1,1,0,1],  # Cold
        [0,1,1,0,1,0],  # Migraine
        [1,1,1,1,1,0],  # Severe Flu
        [0,1,0,0,0,1],  # Cold mild
        [0,0,1,0,1,1],  # Migraine
        [1,1,0,1,0,0],  # Flu
        [0,0,1,1,1,0],  # Migraine
    ])

    y = np.array([0,1,2,0,1,2,0,2])

    model = Sequential([
        Dense(16, input_dim=6, activation='relu'),
        Dense(12, activation='relu'),
        Dense(3, activation='softmax')
    ])

    model.compile(loss='sparse_categorical_crossentropy',
                  optimizer='adam',
                  metrics=['accuracy'])

    model.fit(X, y, epochs=300, verbose=0)

    return model

model = build_and_train_model()

# ---------------- DISEASES ----------------
diseases = ["Flu", "Cold", "Migraine"]

# ---------------- DOCTORS ----------------
doctors = {
    "Flu": ["Dr. Anil Kumar", "Dr. Suresh"],
    "Cold": ["Dr. Priya", "Dr. Reddy"],
    "Migraine": ["Dr. Sharma", "Dr. Kavya"]
}

# ---------------- FUNCTIONS ----------------
def add_patient(name, age):
    patients.append({"name": name, "age": age})

def add_appointment(patient, doctor, disease):
    appointments.append({
        "patient": patient,
        "doctor": doctor,
        "disease": disease
    })

# ---------------- UI ----------------
st.title("🏥 AI Hospital Management System (Improved)")

menu = st.sidebar.selectbox(
    "Menu",
    ["Dashboard", "Add Patient", "AI Diagnosis", "Patients", "Appointments"]
)

# ---------------- DASHBOARD ----------------
if menu == "Dashboard":
    st.subheader("📊 Dashboard")
    st.metric("Total Patients", len(patients))
    st.metric("Total Appointments", len(appointments))

# ---------------- ADD PATIENT ----------------
elif menu == "Add Patient":
    st.subheader("➕ Add Patient")

    name = st.text_input("Name")
    age = st.number_input("Age", 1, 100)

    if st.button("Add Patient"):
        add_patient(name, age)
        st.success("Patient Added Successfully")

# ---------------- AI DIAGNOSIS ----------------
elif menu == "AI Diagnosis":
    st.subheader("🧠 Disease Prediction")

    patient_name = st.text_input("Patient Name")

    st.write("Select Symptoms:")

    fever = st.checkbox("Fever")
    cough = st.checkbox("Cough")
    headache = st.checkbox("Headache")
    fatigue = st.checkbox("Fatigue")
    body_pain = st.checkbox("Body Pain")
    cold = st.checkbox("Cold")

    if st.button("Predict Disease"):
        x = np.array([[int(fever), int(cough), int(headache),
                       int(fatigue), int(body_pain), int(cold)]])

        prediction = model.predict(x, verbose=0)
        disease = diseases[np.argmax(prediction)]

        st.success(f"Predicted Disease: {disease}")

        st.subheader("👨‍⚕️ Recommended Doctors")

        selected_doctor = st.selectbox("Choose Doctor", doctors[disease])

        if st.button("Book Appointment"):
            add_appointment(patient_name, selected_doctor, disease)
            st.success("Appointment Booked Successfully!")

# ---------------- PATIENT LIST ----------------
elif menu == "Patients":
    st.subheader("📋 Patients List")

    if len(patients) == 0:
        st.info("No patients added")
    else:
        for p in patients:
            st.write(f"Name: {p['name']} | Age: {p['age']}")

# ---------------- APPOINTMENTS ----------------
elif menu == "Appointments":
    st.subheader("📋 Appointments List")

    if len(appointments) == 0:
        st.info("No appointments booked yet")
    else:
        for a in appointments:
            st.write(f"Patient: {a['patient']} | Doctor: {a['doctor']} | Disease: {a['disease']}")