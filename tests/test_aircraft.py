from src.aircraft import Aircraft

def test_aircraft_creation():
    aircraft = Aircraft(
        icao24="abc123",
        callsign="TEST01",
        latitude=44.43,
        longitude=26.10,
        altitude_m=10000,
        velocity_m_s=230,
        track=90,
        vertical_rate_m_s=0,
        on_ground=False
    )

    assert aircraft.icao24 == "abc123"
    assert aircraft.callsign == "TEST01"
    assert aircraft.altitude_m == 10000
    assert aircraft.velocity_m_s == 230
    assert aircraft.on_ground is False