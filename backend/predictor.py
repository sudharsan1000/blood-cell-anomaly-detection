
import joblib
import pandas as pd
from config import *

model=joblib.load(MODEL_PATH)
scaler=joblib.load(SCALER_PATH)
features=joblib.load(FEATURE_PATH)

def predict(input_dict):
    df=pd.DataFrame(input_dict,index=[0])
    df=df[features]
    scaled=scaler.transform(df)
    prediction=model.predict(scaled)
    prob=model.predict_proba(scaled)
    return prediction,prob
