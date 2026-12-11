
# AI Hospital Management System

A Python-based hospital management application integrating Streamlit and TensorFlow to manage patient information, predict diseases based on symptoms, recommend doctors, and book appointments.

## Features

- **Dashboard:** Displays patient and appointment statistics.
- **Patient Registration:** Add patients with basic information.
- **AI Disease Prediction:** Predicts Flu, Cold, or Migraine based on six selected symptoms.
- **Doctor Recommendations:** Suggests doctors based on predicted conditions.
- **Appointment Booking:** Book appointments with recommended doctors.
- **Patient Records:** View registered patients.
- **Appointment Records:** View booked appointments.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application interface |
| NumPy | Numerical operations |
| TensorFlow / Keras | Neural network model |

## AI Model

The application uses a feed-forward neural network with:
- Input layer: 6 symptom features
- Hidden layers: 16 and 12 neurons
- Output layer: 3 disease classes
- Activation functions: ReLU and Softmax
- Optimizer: Adam
- Loss: Sparse categorical cross-entropy

## Project Structure

```text
AI-Hospital-Management-System/
├── app.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Hospital-Management-System.git
cd AI-Hospital-Management-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Note

This is an educational demonstration project. Its disease predictions are based on a small illustrative dataset and are not intended for clinical diagnosis or medical decision-making.

Patient and appointment records are maintained in memory and are not persisted between application restarts.
