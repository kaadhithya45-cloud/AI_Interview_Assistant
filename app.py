import streamlit as st
from groq import Groq

st.set_page_config(page_title = "AI_Assistant")
st.title("AI ASSISTASNT")
st.caption("Created by Aadhithya K")

role = st.selectbox("Job Role",["Python Developer","Java Developer","Data Analyst","Full Stack Developer"])
