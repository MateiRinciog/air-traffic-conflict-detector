import math as m
import numpy as np

R = 6371000 #m

def velocity_components(velocity_m_s, track):
    track_rad = m.radians(track)
    Vx = velocity_m_s * m.sin(track_rad)
    Vy = velocity_m_s * m.cos(track_rad)
    
    return np.array([Vx, Vy])

def vector_module(vector):
    return np.linalg.norm(vector)
    
def relative_position(position_vector_1, position_vector_2):
    return np.array(position_vector_2) - np.array(position_vector_1)
      
def relative_velocity(velocity_vector_1, velocity_vector_2):
    return np.array(velocity_vector_2) - np.array(velocity_vector_1)

def horizontal_separation(position1, position2):
    relative_vector = relative_position(position1, position2)
    return np.linalg.norm(relative_vector)

def vertical_separation(h1, h2):
    return m.fabs(h1 - h2)

def equirectangular_projection(lat1, lat2, lon1, lon2):
    lat1_rad = m.radians(lat1)
    lat2_rad = m.radians(lat2)
    lon1_rad = m.radians(lon1)
    lon2_rad = m.radians(lon2)
    
    dx = R * (lon2_rad - lon1_rad) * m.cos((lat1_rad + lat2_rad) / 2)
    dy = R * (lat2_rad - lat1_rad)
    
    return np.array([dx, dy])
    
    
    
