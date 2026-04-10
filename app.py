
import streamlit as st
from frontend.dashboard import show_dashboard
from frontend.prediction import show_prediction
from frontend.batch import show_batch
from frontend.insights import show_insights

st.set_page_config(page_title="BloodCell AI",layout="wide")

st.sidebar.title("BloodCell AI System")

page = st.sidebar.radio("Navigation",[
"Dashboard",
"Single Prediction",
"Batch Prediction",
"Model Insights"
])

if page=="Dashboard":
    show_dashboard()
elif page=="Single Prediction":
    show_prediction()
elif page=="Batch Prediction":
    show_batch()
elif page=="Model Insights":
    show_insights()
