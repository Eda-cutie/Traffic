import pandas as pd

def compute_kpis(df):
    """
    Compute average vehicle count, speed, and estimated travel time
    """
    kpis = {}
    kpis['avg_vehicle_count'] = df['vehicle_count'].mean()
    kpis['avg_speed'] = df['avg_speed'].mean()
    kpis['avg_travel_time'] = 1 / (df['avg_speed'].mean()/60)  # simple estimate
    return kpis
