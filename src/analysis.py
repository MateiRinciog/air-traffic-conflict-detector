from itertools import combinations
from src.data_loader import aircrafts
import pandas as pd
import numpy as np
from src.conflict_detection import detect_conflict
from src.calculations import equirectangular_projection, velocity_components

def analyze_traffic():
    list_of_aircrafts = aircrafts()
    list_of_conflicts = []

    for aircraft1, aircraft2 in combinations(list_of_aircrafts, 2):
        position1 = np.array([0.0, 0.0])
        position2 = equirectangular_projection(
            aircraft1.latitude,
            aircraft2.latitude,
            aircraft1.longitude,
            aircraft2.longitude,
        )

        velocity1 = velocity_components(aircraft1.velocity_m_s, aircraft1.track)
        velocity2 = velocity_components(aircraft2.velocity_m_s, aircraft2.track)

        conflict_detector = detect_conflict(
            position1,
            position2,
            velocity1,
            velocity2,
            300,
            9260,
            aircraft1.altitude_m,
            aircraft1.vertical_rate_m_s,
            aircraft2.altitude_m,
            aircraft2.vertical_rate_m_s,
            304.8,
        )

        print(f"{aircraft1.callsign} - {aircraft2.callsign} -> {conflict_detector}")

        if conflict_detector == "CONFLICT":
            list_of_conflicts.append((aircraft1, aircraft2))

    return list_of_aircrafts, list_of_conflicts
    
    


    

    
    
    


