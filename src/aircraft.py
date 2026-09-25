from dataclasses import dataclass

@dataclass(frozen= True)
class Aircraft:
    
    icao24: str
    callsign: str 
    latitude: float
    longitude: float
    altitude_m: float
    velocity_m_s: float
    track: float
    vertical_rate_m_s: float 
    on_ground: bool
         