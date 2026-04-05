
import streamlit as st
from simulation import run_simulation

st.title("Lamport Mutual Exclusion Simulation")

n = st.slider("Number of Processes", 2, 10, 3)

if st.button("Run Simulation"):
    st.write(f"Running simulation with {n} processes...")
    run_simulation(n)