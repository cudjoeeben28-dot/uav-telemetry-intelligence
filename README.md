# UAV Telemetry Intelligence System

## 1. Project Overview

The UAV Telemetry Intelligence System is a Python-based application designed to analyse simulated drone flight data, identify unusual flight behaviour and generate flight reports.

The system combines statistical analysis, threshold-based warnings, anomaly detection and data visualisation.

## 2. Key Features

- **Telemetry analysis:** Calculates average altitude, maximum speed, minimum battery level and average speed.
- **Flight warnings:** Identifies low battery, high speed, high altitude and high pitch conditions.
- **Anomaly detection:** Uses statistical Z-scores to identify unusual telemetry readings.
- **Data visualisation:** Generates graphs showing altitude, speed and battery levels over time.
- **Automated reporting:** Combines flight statistics, warnings and anomalies into one report.
- **Automated testing:** Uses PyTest to verify application functionality.

## 3. System Architecture

```text
UAV Flight Data (CSV)
        |
        v
Telemetry Analysis
        |
        +---- Flight Statistics
        |
        +---- Threshold Warnings
        |
        +---- Z-score Anomaly Detection
        |
        +---- Flight Visualisation
        |
        v
Combined Flight Intelligence Report
        |
        +---- Anomaly CSV
        +---- Flight Analysis PNG
```

## 4. Technologies Used

- Python 3.10
- Pandas
- Matplotlib
- PyTest
- PyTest-Cov
- Git and GitHub
- Ubuntu 22.04 (WSL2)

## 5. Project Structure

```text
uav-telemetry/
├── data/
│   └── flight_data.csv
├── outputs/
│   ├── anomaly_report.csv
│   └── flight_analysis.png
├── src/
│   ├── __init__.py
│   ├── analyse_flight.py
│   ├── detect_anomalies.py
│   ├── flight_report.py
│   └── visualise_flight.py
├── tests/
│   └── test_telemetry.py
├── .gitignore
├── README.md
└── requirements.txt
```

## 6. Installation

Clone the repository:

```bash
git clone https://github.com/cudjoeeben28-dot/uav-telemetry-intelligence.git
cd uav-telemetry-intelligence
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. Running the Application

Run the combined flight intelligence report:

```bash
python3 -m src.flight_report
```

Run the flight visualisation:

```bash
python3 -m src.visualise_flight
```

Run automated tests:

```bash
python3 -m pytest -v
```

Measure test coverage:

```bash
python3 -m pytest --cov=src --cov-report=term-missing
```

## 8. Testing Results

The current development version has:

- 14 passing automated tests.
- 92% overall code coverage.

These results reflect the development environment and test dataset used during this exercise.

## 9. Limitations

The current implementation uses simulated telemetry data and simple statistical methods. The Z-score threshold and fixed warning limits are illustrative, not validated UAV operational safety limits.

The system has not yet been validated using live drone telemetry or operational flight trials.

## 10. Future Improvements

- Real-time UAV telemetry integration.
- Machine-learning-based anomaly detection.
- Live flight monitoring dashboard.
- GPS trajectory visualisation.
- Automated PDF flight reports.
- Integration with ROS 2 and PX4.
