def predict_state(time_s, position, velocity, altitude_m, vertical_rate):
    
    future_horizontal_position = position + velocity * time_s
    future_altitude = altitude_m + vertical_rate * time_s
    
    return future_horizontal_position, future_altitude

