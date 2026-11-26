# UAV Telemetry Intelligence System

## Project Overview

A Python-based application for analysing simulated Unmanned Aerial Vehicle (UAV) telemetry data. The system processes flight measurements, calculates basic performance statistics and identifies abnormal flight conditions.

## Features

- Reads UAV telemetry from CSV files.
- Calculates average altitude and flight speed.
- Identifies low battery conditions.
- Detects unusually high speed, altitude and pitch.
- Generates a basic flight monitoring report.

## Technologies

- Python 3
- Pandas
- Git and GitHub
- Ubuntu 22.04 (WSL2)

## Project Structure

```text
uav-telemetry-intelligence/
├── data/
│   └── flight_data.csv
├── src/
│   └── analyse_flight.py
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/cudjoeeben28-dot/uav-telemetry-intelligence.git
cd uav-telemetry-intelligence
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python3 src/analyse_flight.py
```

## Dataset

The project uses simulated UAV telemetry containing timestamps, altitude, speed, battery level and aircraft pitch.

## Limitations

The dataset and warning thresholds are illustrative. They are not validated operational limits and must not be used as real-world flight-safety criteria.

## Future Improvements

- Automated data validation.
- PyTest unit testing.
- Flight warning export to CSV.
- Telemetry visualisation.
- Integration with real UAV telemetry streams.
