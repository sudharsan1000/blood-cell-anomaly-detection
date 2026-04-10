
import streamlit as st
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from config import *

def show_insights():

    st.title("Model Explainability Dashboard")

    model=joblib.load(MODEL_PATH)
    features=joblib.load(FEATURE_PATH)

    st.subheader("Feature Importance (What model uses most)")

    if hasattr(model,"feature_importances_"):

        imp=model.feature_importances_

        fig,ax=plt.subplots(figsize=(8,8))

        sns.barplot(x=imp,y=features,ax=ax)

        st.pyplot(fig)

        st.write("Higher values mean the feature contributes more to anomaly detection decisions.")

    st.subheader("How to interpret")

    st.write("Top features influence predictions most. Example: If nucleus area importance is high, model relies heavily on nuclear morphology.")
