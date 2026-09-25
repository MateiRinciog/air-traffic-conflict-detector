import pandas as pd
from src.aircraft import Aircraft
from src.data_cleaner import clean_data
from src.validation import validate_aircraft

def aircrafts():
    
    aircraft_list = []
    df = clean_data()

    for _, row in df.iterrows():
        aircraft = Aircraft(
            icao24= row[0],
            callsign= row[1],
            latitude= row[6],
            longitude= row[5],
            altitude_m= row[7],
            velocity_m_s= row[9],
            track= row[10],
            vertical_rate_m_s= row[11],
            on_ground= row[8]
        )
        
        if validate_aircraft(aircraft):
            aircraft_list.append(aircraft)

    return aircraft_list
    


