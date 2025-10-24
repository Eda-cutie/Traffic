def rule_based_signal_control(vehicle_count, max_green=60, min_green=10):
    """
    Adjust green time based on vehicle count
    """
    green_time = min_green + int((vehicle_count / 50) * (max_green - min_green))
    return green_time
