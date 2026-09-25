from src.calculations import vector_module, relative_velocity, relative_position, horizontal_separation, vertical_separation
import numpy as np

def tcpa(position1, position2, velocity1, velocity2):
    if  np.dot(relative_velocity(velocity1, velocity2), relative_velocity(velocity1, velocity2)) == 0:
        tCPA = None
        return tCPA
    tCPA = -((np.dot(relative_position(position1, position2), relative_velocity(velocity1, velocity2))) / np.dot(relative_velocity(velocity1, velocity2), relative_velocity(velocity1, velocity2)))
    return tCPA

def cpa(position1, position2, velocity1, velocity2):
    if tcpa(position1, position2, velocity1, velocity2) is None:
        rCPA = relative_position(position1, position2)
        return vector_module(rCPA)
        
    rCPA = relative_position(position1, position2) + relative_velocity(velocity1, velocity2) * tcpa(position1, position2, velocity1, velocity2)
    return vector_module(rCPA)

def vertical_separation_at_cpa(position1, position2, velocity1, velocity2, altitude1_m, vertical1_rate, altitude2_m, vertical2_rate):
    
    if tcpa(position1, position2, velocity1, velocity2) is None:
        h1 = altitude1_m
        h2 = altitude2_m
        return abs(h2 - h1)
        
    h1 = altitude1_m + vertical1_rate * tcpa(position1, position2, velocity1, velocity2)
    h2 = altitude2_m + vertical2_rate * tcpa(position1, position2, velocity1, velocity2)
    return abs(h2 - h1)

 
def detect_conflict(position1, position2, velocity1, velocity2, tlookahead, dhorizontal, altitude1_m, vertical1_rate, altitude2_m, vertical2_rate, dvertical):
    
    current_vertical_separation = vertical_separation(altitude1_m, altitude2_m)
    current_horizontal_separation = horizontal_separation(position1, position2)
    
    if current_horizontal_separation < dhorizontal and current_vertical_separation < dvertical:
        return "CONFLICT"
    
    tCPA = tcpa(position1, position2, velocity1, velocity2)
    
    if tCPA is None:
        if current_horizontal_separation >= dhorizontal:
            return "NO CONFLICT"
        
        delta_h = altitude2_m - altitude1_m
        vertical_rate_relative = vertical2_rate - vertical1_rate
        
        if vertical_rate_relative == 0 :
            if abs(delta_h) < dvertical:
                return "CONFLICT"
            else:
                return "NO CONFLICT"
        else:
            t_vertical = -(delta_h / vertical_rate_relative)  
            t_vertical = max(0, min(t_vertical, tlookahead))  
            h1_at_t = altitude1_m + vertical1_rate * t_vertical
            h2_at_t = altitude2_m + vertical2_rate * t_vertical
            vertical_separation_at_t = abs(h2_at_t - h1_at_t)
            
            if vertical_separation_at_t < dvertical:
                return "CONFLICT"
            else:
                return "NO CONFLICT"
    else:
        if tCPA < 0:
            return "NO CONFLICT"
        if tCPA > tlookahead:
            return "NO CONFLICT"
        
        cpa_distance = cpa(position1, position2, velocity1, velocity2)
        vertical_sep = vertical_separation_at_cpa(position1, position2, velocity1, velocity2, altitude1_m, vertical1_rate, altitude2_m, vertical2_rate)

        if cpa_distance < dhorizontal and vertical_sep < dvertical:
            return "CONFLICT"
        else:
            return "NO CONFLICT"
        
        