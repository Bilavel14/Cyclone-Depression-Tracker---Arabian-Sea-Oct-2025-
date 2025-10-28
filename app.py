import streamlit as st

# --- Streamlit Page Config ---
st.set_page_config(page_title="Cyclone Depression Tracker", layout="wide")

# --- Main Title ---
st.title("🌊 Cyclone Depression Tracker – Arabian Sea (Oct 2025)")
st.markdown("""
This app shows an interactive cyclone tracker generated using Folium.
It visualises the depression path, intensity, and distance from key coastal cities.
""")

# --- Display HTML Map ---
st.components.v1.html(open("index.html", "r", encoding="utf-8").read(), height=700)
