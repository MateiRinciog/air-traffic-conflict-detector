# Air Traffic Conflict Detector

A Python-based air traffic conflict detection system that uses live ADS-B aircraft data from the OpenSky Network.

The application retrieves aircraft states from a selected geographic area, cleans and validates the data, converts geographic coordinates into a local Cartesian reference frame, analyzes every aircraft pair, predicts their relative motion, and detects potential loss of separation using CPA and TCPA calculations.

The project was developed as an aerospace engineering and Python portfolio project, with emphasis on aircraft motion, geometry, prediction, and modular software design.

---

## Features

- Live ADS-B aircraft data from the OpenSky Network API
- Geographic filtering using a bounding box
- Data cleaning and validation
- Aircraft representation using Python `dataclass`
- Equirectangular geographic projection
- Velocity decomposition using aviation true track
- Relative position and relative velocity calculations
- TCPA — Time to Closest Point of Approach
- CPA — Closest Point of Approach
- Vertical separation prediction
- Pairwise conflict detection
- Configurable conflict thresholds
- Automatic analysis of all unique aircraft pairs
- Air traffic visualization
- Predicted conflict trajectory visualization
- Altitude prediction visualization
- Automated unit testing with `pytest`

---

## Project Structure

```text
air-traffic-conflict-detector/
├── data/
├── plots/
│   ├── air_traffic_situation.png
│   ├── conflict_*.png
│   └── altitude_*.png
├── src/
│   ├── __init__.py
│   ├── aircraft.py
│   ├── analysis.py
│   ├── calculations.py
│   ├── conflict_detection.py
│   ├── data_cleaner.py
│   ├── data_fetcher.py
│   ├── data_loader.py
│   ├── prediction.py
│   ├── validation.py
│   └── visualization.py
├── tests/
│   ├── test_aircraft.py
│   ├── test_calculations.py
│   ├── test_conflict_detection.py
│   └── test_prediction.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## Project Workflow

```text
OpenSky Network API
        ↓
data_fetcher.py
        ↓
data_cleaner.py
        ↓
data_loader.py
        ↓
Aircraft objects
        ↓
analysis.py
        ↓
Aircraft pair generation
        ↓
conflict_detection.py
        ↓
CPA / TCPA / separation analysis
        ↓
Conflict results
        ↓
visualization.py
```

---

## Aircraft Data Model

Each aircraft is represented as an immutable Python dataclass containing:

```text
icao24
callsign
latitude
longitude
altitude_m
velocity_m_s
track
vertical_rate_m_s
on_ground
```

Only aircraft with valid data and `on_ground = False` are passed to the conflict detection algorithm.

---

## Data Source

Live aircraft state vectors are retrieved from the OpenSky Network REST API:

```text
https://opensky-network.org/api/states/all
```

A geographic bounding box is included in the request so that only aircraft inside the selected region are retrieved.

This significantly reduces the number of pairwise calculations compared with analyzing global air traffic.

---

## Data Processing

The API response is converted into a Pandas DataFrame.

Only the fields required by the conflict detector are retained:

```text
icao24
callsign
longitude
latitude
barometric altitude
on-ground status
velocity
true track
vertical rate
```

The cleaning stage removes:

- aircraft with missing values required by the detector
- duplicate aircraft based on `icao24`
- aircraft currently on the ground

Callsigns are also normalized before aircraft objects are created.

---

# Mathematical Model

The conflict detector assumes constant velocity, track, and vertical rate during a short prediction interval.

This is a simplified kinematic model intended for educational and engineering analysis.

---

## Velocity Components

OpenSky provides aircraft ground speed and true track.

Aviation track is measured clockwise from North:

```text
0°   = North
90°  = East
180° = South
270° = West
```

The velocity components are therefore calculated as:

```text
Vx = V · sin(track)
Vy = V · cos(track)
```

where:

```text
Vx = East-West velocity component
Vy = North-South velocity component
```

---

## Equirectangular Projection

Latitude and longitude are converted into a local Cartesian East-North coordinate system.

For two nearby aircraft:

```text
dx = R · Δlongitude · cos(mean latitude)

dy = R · Δlatitude
```

where:

```text
R = Earth radius ≈ 6,371,000 m
```

The approximation is suitable for the relatively short distances used in local conflict detection.

---

## Relative Position

For aircraft 1 and aircraft 2:

```text
r_rel = r2 - r1
```

The resulting vector describes the position of aircraft 2 relative to aircraft 1.

---

## Relative Velocity

```text
v_rel = v2 - v1
```

This describes how the separation between the two aircraft changes with time.

---

## TCPA — Time to Closest Point of Approach

The time at which the two aircraft reach their minimum predicted horizontal separation is:

```text
TCPA = -(r_rel · v_rel) / (v_rel · v_rel)
```

If:

```text
TCPA < 0
```

the closest point of approach occurred in the past.

If relative velocity is zero, TCPA is undefined because the horizontal separation remains constant.

---

## CPA — Closest Point of Approach

The relative position at TCPA is:

```text
r_CPA = r_rel + v_rel · TCPA
```

The minimum predicted horizontal separation is then:

```text
CPA = |r_CPA|
```

---

## Vertical Prediction

Aircraft altitude is predicted using:

```text
h(t) = h0 + vertical_rate · t
```

This allows the system to calculate the vertical separation between aircraft at the predicted closest point of approach.

---

# Conflict Detection

The current model uses the following working thresholds:

```text
Look-ahead time:
300 s

Horizontal separation:
9260 m = 5 NM

Vertical separation:
304.8 m = 1000 ft
```

A potential future conflict is detected when:

```text
0 <= TCPA <= look-ahead time
```

and:

```text
CPA < horizontal separation threshold
```

and:

```text
vertical separation at TCPA < vertical separation threshold
```

The detector also handles special cases including:

- aircraft already inside the separation thresholds
- negative TCPA
- zero relative horizontal velocity
- changing vertical separation with constant horizontal separation

These thresholds are used as working values for this educational model and should not be interpreted as universal operational ATC separation minima.

---

# Pairwise Traffic Analysis

For `n` aircraft, every unique pair is analyzed.

For example, 26 aircraft produce:

```text
26 × 25 / 2 = 325 aircraft pairs
```

Python's `itertools.combinations()` is used so that each pair is analyzed only once.

For example:

```text
A1 - A2
A1 - A3
A1 - A4
A2 - A3
A2 - A4
A3 - A4
```

The reverse combinations are not repeated.

---

# Visualizations

## Air Traffic Situation

The current aircraft positions are projected into a common local East-North coordinate system.

Each point represents one aircraft and is labeled using its callsign.

![Air Traffic Situation](plots/air_traffic_situation.png)

---

## Predicted Conflict Trajectory

When a conflict is detected, the future trajectories of both aircraft are predicted over the look-ahead interval.

The plot also marks their positions at TCPA.

![Conflict Trajectory](plots/conflict_4520eb_4bc896.png)

---

## Altitude Prediction

The predicted altitude of both aircraft is plotted over time.

The vertical dashed line represents TCPA.

![Altitude Prediction](plots/altitude_4520eb_4bc896.png)

---

# Installation

Clone the repository and move into the project directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Application

Run the project from the repository root:

```bash
python main.py
```

The application will:

```text
retrieve live aircraft data
→ clean and validate the data
→ create Aircraft objects
→ analyze all aircraft pairs
→ detect potential conflicts
→ display the current traffic situation
→ generate additional plots for detected conflicts
```

Generated figures are saved inside:

```text
plots/
```

---

# Testing

The project includes automated unit tests for:

```text
Aircraft object creation
Velocity decomposition
Vector magnitude
Relative position
Relative velocity
Horizontal separation
Vertical separation
Equirectangular projection
Aircraft state prediction
TCPA
CPA
Zero relative velocity
Conflict detection
No-conflict scenarios
```

Run the tests using:

```bash
python -m pytest
```

Current test result:

```text
16 passed
```

---

# Technologies

```text
Python
NumPy
Pandas
Matplotlib
Requests
Pytest
OpenSky Network REST API
```

---

# Limitations

This project is a simplified educational air traffic conflict detection system.

The prediction model assumes:

```text
constant ground speed
constant true track
constant vertical rate
short prediction intervals
local planar approximation of the Earth
```

It does not model aircraft acceleration, turns, flight plans, controller clearances, wind evolution, navigation uncertainty, or operational ATC procedures.

The software is not intended for operational or safety-critical air traffic control use.

---

## Development Assistance

OpenAI ChatGPT was used only as a review and feedback tool during this project.

The assistance included:
- reviewing the existing code;
- checking the overall project structure;
- identifying possible issues or inconsistencies;
- suggesting improvements where necessary;
- reviewing the conflict-detection logic;
- providing feedback on the final implementation;
- assisting with the presentation and documentation of the project on GitHub.

The project code and implementation were developed independently, while ChatGPT was used primarily for verification and review.

---

# Future Improvements

Possible future extensions include:

- continuous aircraft state updates
- conflict monitoring across multiple consecutive snapshots
- alert severity levels
- interactive geographic maps
- aircraft trajectory history
- more advanced trajectory prediction
- uncertainty modeling
- spatial indexing for faster pair filtering
- integration with radar tracking algorithms
- Kalman filtering
- conflict resolution suggestions
