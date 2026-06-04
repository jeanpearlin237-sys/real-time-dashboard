import streamlit as st
import time
import random

st.title(" Real-Time Dashboard")

st.write("Live Data Simulation Dashboard")

placeholder1 = st.empty()
placeholder2 = st.empty()
placeholder3 = st.empty()

for i in range(1, 101):
    cpu = random.randint(10, 100)
    memory = random.randint(20, 90)
    users = random.randint(50, 500)

    placeholder1.metric("CPU Usage", f"{cpu}%")
    placeholder2.metric("Memory Usage", f"{memory}%")
    placeholder3.metric("Active Users", users)

    time.sleep(0.1)

st.success("Dashboard Loaded Successfully 🚀")