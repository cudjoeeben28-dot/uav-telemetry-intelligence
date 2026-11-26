import pandas as pd

# Warning thresholds (illustrative values for this exercise)
LOW_BATTERY = 25
HIGH_SPEED = 20
HIGH_ALTITUDE = 120
HIGH_PITCH = 15


def load_telemetry(file_path):
    """Load and validate UAV telemetry data."""
    data = pd.read_csv(file_path)

    required_columns = [
        "timestamp",
        "altitude_m",
        "speed_mps",
        "battery_pct",
        "pitch_deg"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    if data.empty:
        raise ValueError("The telemetry file is empty.")

    return data


def analyse_telemetry(data):
    """Identify warning conditions in the telemetry data."""
    warnings = []

    for _, row in data.iterrows():

        if row["battery_pct"] < LOW_BATTERY:
            warnings.append((row["timestamp"], "LOW BATTERY"))

        if row["speed_mps"] > HIGH_SPEED:
            warnings.append((row["timestamp"], "HIGH SPEED"))

        if row["altitude_m"] > HIGH_ALTITUDE:
            warnings.append((row["timestamp"], "HIGH ALTITUDE"))

        if row["pitch_deg"] > HIGH_PITCH:
            warnings.append((row["timestamp"], "HIGH PITCH"))

    return warnings


def generate_report(data):
    """Calculate summary statistics for the flight."""
    return {
        "average_altitude": data["altitude_m"].mean(),
        "maximum_speed": data["speed_mps"].max(),
        "minimum_battery": data["battery_pct"].min(),
        "average_speed": data["speed_mps"].mean()
    }


def main():
    data = load_telemetry("data/flight_data.csv")

    report = generate_report(data)

    print("UAV FLIGHT REPORT")
    print("-----------------")

    print("Average altitude:", report["average_altitude"], "m")
    print("Maximum speed:", report["maximum_speed"], "m/s")
    print("Minimum battery:", report["minimum_battery"], "%")
    print("Average speed:", report["average_speed"], "m/s")

    print("\nFlight warnings:")

    warnings = analyse_telemetry(data)

    for timestamp, warning in warnings:
        print(timestamp, "-", warning)


if __name__ == "__main__":
    main()
