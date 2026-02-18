import streamlit as st
import pandas as pd
import random
from sklearn.ensemble import RandomForestClassifier

# ---------- Create small demo dataset ----------
data = []
for i in range(500):
    amount = random.randint(100, 5000)
    login_attempts = random.randint(1, 3)
    location_change = random.randint(0, 1)
    device_change = random.randint(0, 1)

    # Fraud pattern
    if random.random() < 0.15:
        amount = random.randint(7000, 20000)
        login_attempts = random.randint(4, 8)
        location_change = 1
        device_change = 1
        label = 1
    else:
        label = 0

    data.append([amount, login_attempts, location_change, device_change, label])

df = pd.DataFrame(data, columns=[
    "amount","login_attempts","location_change","device_change","fraud"
])

# ---------- Train model ----------
X = df[["amount","login_attempts","location_change","device_change"]]
y = df["fraud"]

model = RandomForestClassifier()
model.fit(X, y)

# ---------- Streamlit UI ----------
st.title("E-Commerce Fraud Detection System")

amount = st.number_input("Transaction Amount")
login_attempts = st.number_input("Login Attempts", 1, 10)
location_change = st.selectbox("Location Changed?", [0,1])
device_change = st.selectbox("Device Changed?", [0,1])

if st.button("Check Transaction"):
    prediction = model.predict([[amount, login_attempts, location_change, device_change]])

    if prediction[0] == 1:
        st.error("Fraudulent Transaction Detected")
    else:
        st.success("Transaction is Legitimate")
