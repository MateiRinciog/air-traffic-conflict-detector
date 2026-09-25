import math

def validate_aircraft(aircraft):
    if not aircraft.icao24:
        return False

    if not -90 <= aircraft.latitude <= 90:
        return False

    if not -180 <= aircraft.longitude <= 180:
        return False

    if aircraft.velocity_m_s < 0:
        return False

    if not 0 <= aircraft.track < 360:
        return False

    if not math.isfinite(aircraft.altitude_m):
        return False

    if not math.isfinite(aircraft.vertical_rate_m_s):
        return False

    return True


def validate_conflict_parameters(tlookahead, dhorizontal, dvertical):
    if tlookahead <= 0:
        raise ValueError("tlookahead must be positive")

    if dhorizontal <= 0:
        raise ValueError("dhorizontal must be positive")

    if dvertical <= 0:
        raise ValueError("dvertical must be positive")