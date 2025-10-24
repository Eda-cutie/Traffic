import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def predict_traffic(df):
    """
    Simple prediction: next step vehicle_count using linear regression
    """
    predictions = []
    for i in df['intersection_id'].unique():
        sub = df[df['intersection_id']==i]
        X = np.arange(len(sub)).reshape(-1,1)
        y = sub['vehicle_count'].values
        model = LinearRegression().fit(X, y)
        pred = model.predict(np.array([[len(sub)]]))[0]
        predictions.append({'intersection_id': i, 'predicted_count': int(pred)})
    return predictions
