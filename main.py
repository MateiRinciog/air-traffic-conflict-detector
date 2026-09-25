from src.analysis import analyze_traffic
from src.visualization import plot_air_traffic, plot_conflict_trajectory, plot_altitude_prediction

def main():
    list_of_aircrafts, list_of_conflicts = analyze_traffic()

    print(f"\nAircraft analyzed: {len(list_of_aircrafts)}")
    print(f"Conflicts detected: {len(list_of_conflicts)}")

    plot_air_traffic(list_of_aircrafts)

    for aircraft1, aircraft2 in list_of_conflicts:
        plot_conflict_trajectory(aircraft1, aircraft2)
        plot_altitude_prediction(aircraft1, aircraft2)

if __name__ == "__main__":
    main()