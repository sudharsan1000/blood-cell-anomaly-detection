
import streamlit as st
import pandas as pd
import joblib
from config import *

def show_batch():

    st.title("Batch Medical Prediction")

    file=st.file_uploader("Upload dataset CSV")

    if file:

        data=pd.read_csv(file)

        model=joblib.load(MODEL_PATH)
        scaler=joblib.load(SCALER_PATH)
        features=joblib.load(FEATURE_PATH)

        data=data[features]

        scaled=scaler.transform(data)

        pred=model.predict(scaled)

        data["Prediction Label"]=pred

        data["Prediction Label"]=data["Prediction Label"].map({
        0:"Normal",
        1:"Anomaly"
        })

        st.write(data)

        st.download_button(
        "Download results",
        data.to_csv(index=False),
        "results.csv"
        )
