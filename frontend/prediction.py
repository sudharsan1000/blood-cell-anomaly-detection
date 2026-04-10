
import streamlit as st
from backend.predictor import predict

def show_prediction():

    st.title("Single Cell Medical Prediction")

    inputs={}

    col1,col2=st.columns(2)

    with col1:
        inputs['cell_diameter_um']=st.number_input("Cell diameter (um)",15.0)
        inputs['nucleus_area_pct']=st.number_input("Nucleus area %",25.0)
        inputs['chromatin_density']=st.number_input("Chromatin density",0.5)
        inputs['cytoplasm_ratio']=st.number_input("Cytoplasm ratio",0.4)
        inputs['circularity']=st.number_input("Circularity",0.5)
        inputs['eccentricity']=st.number_input("Eccentricity",0.4)
        inputs['granularity_score']=st.number_input("Granularity",0.3)
        inputs['lobularity_score']=st.number_input("Lobularity",0.2)
        inputs['membrane_smoothness']=st.number_input("Membrane smoothness",0.6)
        inputs['cell_area_px']=st.number_input("Cell area",500.0)
        inputs['perimeter_px']=st.number_input("Perimeter",200.0)

    with col2:
        inputs['mean_r']=st.number_input("Mean R",120.0)
        inputs['mean_g']=st.number_input("Mean G",110.0)
        inputs['mean_b']=st.number_input("Mean B",100.0)
        inputs['stain_intensity']=st.number_input("Stain intensity",0.5)
        inputs['wbc_count_per_ul']=st.number_input("WBC count",7000.0)
        inputs['rbc_count_millions_per_ul']=st.number_input("RBC count",5.0)
        inputs['hemoglobin_g_dl']=st.number_input("Hemoglobin",14.0)
        inputs['hematocrit_pct']=st.number_input("Hematocrit",42.0)
        inputs['platelet_count_per_ul']=st.number_input("Platelets",250000.0)
        inputs['mcv_fl']=st.number_input("MCV",90.0)
        inputs['mchc_g_dl']=st.number_input("MCHC",34.0)

    if st.button("Run Medical Prediction"):
        try:
            pred,prob=predict(inputs)

            st.subheader("Diagnosis Result")

            if pred[0]==1:
                st.error("Anomalous Cell Detected")
            else:
                st.success("Normal Cell")

            st.subheader("Model Confidence")
            st.write({
            "Normal probability":float(prob[0][0]),
            "Anomaly probability":float(prob[0][1])
            })

        except Exception:
            st.error("Feature mismatch. Ensure model files exist.")
