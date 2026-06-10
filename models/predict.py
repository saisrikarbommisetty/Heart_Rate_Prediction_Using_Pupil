import joblib
import pandas as pd

model = joblib.load(
    "models/model.pkl"
)

def predict_hr(features):

    df = pd.DataFrame([features])

    prediction = model.predict(df)

    return round(
        float(prediction[0]),
        2
    )