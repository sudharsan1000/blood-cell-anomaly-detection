
import streamlit as st

def show_dashboard():

    st.title("Blood Cell AI Clinical Dashboard")

    col1,col2,col3,col4=st.columns(4)

    col1.metric("Algorithm","Random Forest")
    col2.metric("Features","22")
    col3.metric("Task","Binary Classification")
    col4.metric("Status","Operational")

    st.write("---")

    st.write("This AI system analyzes morphological and hematological parameters to detect abnormal blood cells.")
