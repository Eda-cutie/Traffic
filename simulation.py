import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_traffic_data(num_intersections=3, num_steps=50):
    """Simulate traffic for multiple intersections"""
    data = []
    current_time = datetime.now()
    for step in range(num_steps):
        for i in range(num_intersections):
            vehicle_count = random.randint(5, 50)
            avg_speed = random.uniform(20, 50)  # km/h
            data.append({
                'timestamp': current_time + timedelta(minutes=step),
                'intersection_id': i,
                'vehicle_count': vehicle_count,
                'avg_speed': avg_speed
            })
    df = pd.DataFrame(data)
    return df
