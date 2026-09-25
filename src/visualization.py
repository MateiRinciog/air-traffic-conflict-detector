import matplotlib.pyplot as plt
import numpy as np
from src.calculations import equirectangular_projection, velocity_components
from src.conflict_detection import tcpa

def plot_air_traffic(list_of_aircrafts):
    if len(list_of_aircrafts) == 0:
        return

    reference_lat = list_of_aircrafts[0].latitude
    reference_lon = list_of_aircrafts[0].longitude

    x_values = [0]
    y_values = [0]
    labels = [list_of_aircrafts[0].callsign]

    for i in range(1, len(list_of_aircrafts)):
        aircraft = list_of_aircrafts[i]
        relative_position = equirectangular_projection(reference_lat, aircraft.latitude, reference_lon, aircraft.longitude)

        x_values.append(relative_position[0] / 1000)
        y_values.append(relative_position[1] / 1000)
        labels.append(aircraft.callsign)

    plt.figure(figsize=(10, 7))
    plt.scatter(x_values, y_values)

    for i in range(len(labels)):
        plt.text(x_values[i], y_values[i], labels[i])

    plt.xlabel("East [km]")
    plt.ylabel("North [km]")
    plt.title("Air Traffic Situation")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/air_traffic_situation.png", dpi=300)
    plt.show()


def plot_conflict_trajectory(aircraft1, aircraft2, tlookahead=300):
    position1 = np.array([0.0, 0.0])
    position2 = equirectangular_projection(aircraft1.latitude, aircraft2.latitude, aircraft1.longitude, aircraft2.longitude)

    velocity1 = np.array(velocity_components(aircraft1.velocity_m_s, aircraft1.track))
    velocity2 = np.array(velocity_components(aircraft2.velocity_m_s, aircraft2.track))

    time_values = np.linspace(0, tlookahead, 100)

    x1 = (position1[0] + velocity1[0] * time_values) / 1000
    y1 = (position1[1] + velocity1[1] * time_values) / 1000

    x2 = (position2[0] + velocity2[0] * time_values) / 1000
    y2 = (position2[1] + velocity2[1] * time_values) / 1000

    plt.figure(figsize=(10, 7))

    plt.plot(x1, y1, label=aircraft1.callsign)
    plt.plot(x2, y2, label=aircraft2.callsign)

    plt.scatter(x1[0], y1[0])
    plt.scatter(x2[0], y2[0])

    t_cpa = tcpa(position1, position2, velocity1, velocity2)

    if t_cpa is not None and 0 <= t_cpa <= tlookahead:
        cpa_position1 = (position1 + velocity1 * t_cpa) / 1000
        cpa_position2 = (position2 + velocity2 * t_cpa) / 1000

        plt.scatter(
            [cpa_position1[0], cpa_position2[0]],
            [cpa_position1[1], cpa_position2[1]],
            marker="x",
            label="Positions at TCPA"
        )

    plt.xlabel("East [km]")
    plt.ylabel("North [km]")
    plt.title(f"Conflict Trajectory: {aircraft1.callsign} - {aircraft2.callsign}")
    plt.grid()
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        f"plots/conflict_{aircraft1.icao24}_{aircraft2.icao24}.png",
        dpi=300
    )

    plt.show()


def plot_altitude_prediction(aircraft1, aircraft2, tlookahead=300):
    time_values = np.linspace(0, tlookahead, 100)

    altitude1 = aircraft1.altitude_m + aircraft1.vertical_rate_m_s * time_values
    altitude2 = aircraft2.altitude_m + aircraft2.vertical_rate_m_s * time_values

    position1 = np.array([0.0, 0.0])
    position2 = equirectangular_projection(aircraft1.latitude, aircraft2.latitude, aircraft1.longitude, aircraft2.longitude)

    velocity1 = np.array(velocity_components(aircraft1.velocity_m_s, aircraft1.track))
    velocity2 = np.array(velocity_components(aircraft2.velocity_m_s, aircraft2.track))

    t_cpa = tcpa(position1, position2, velocity1, velocity2)

    plt.figure(figsize=(10, 7))

    plt.plot(time_values, altitude1, label=aircraft1.callsign)
    plt.plot(time_values, altitude2, label=aircraft2.callsign)

    if t_cpa is not None and 0 <= t_cpa <= tlookahead:
        plt.axvline(x=t_cpa, linestyle="--", label="TCPA")

    plt.xlabel("Time [s]")
    plt.ylabel("Altitude [m]")
    plt.title(f"Altitude Prediction: {aircraft1.callsign} - {aircraft2.callsign}")
    plt.grid()
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        f"plots/altitude_{aircraft1.icao24}_{aircraft2.icao24}.png",
        dpi=300
    )

    plt.show()
    
