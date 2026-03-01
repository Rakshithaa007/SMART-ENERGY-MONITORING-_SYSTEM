import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

st.title("⚡ Smart Energy Monitoring System")

# Generate sample data
days = np.array(range(1, 31)).reshape(-1, 1)
usage = np.array([5,6,7,8,6,7,9,10,8,7,6,5,9,8,7,6,5,4,6,7,8,9,10,8,7,6,5,4,6,7])

df = pd.DataFrame({"Day": days.flatten(), "Energy Usage (kWh)": usage})

st.subheader("📊 Daily Energy Usage")
st.line_chart(df.set_index("Day"))

# ML Model
model = LinearRegression()
model.fit(days, usage)

future_day = np.array([[31]])
prediction = model.predict(future_day)

st.subheader("🔮 Predicted Usage for Day 31")
st.write(f"Predicted Energy Usage: {prediction[0]:.2f} kWh")S