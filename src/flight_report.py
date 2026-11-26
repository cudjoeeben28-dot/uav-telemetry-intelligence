import pandas as pd

from src.analyse_flight import (
    load_telemetry,
    generate_report,
    analyse_telemetry
)

from src.detect_anomalies import (
    detect_anomalies,
    save_anomaly_report
)

from src.visualise_flight import create_flight_visualisation

def generate_flight_report(data):
    """Combine flight statistics, warnings and anomalies."""

    statistics = generate_report(data)

    warnings = analyse_telemetry(data)

    anomalies = detect_anomalies(data)

    return {
        "statistics": statistics,
        "warnings": warnings,
        "anomalies": anomalies
    }


def main():

    data = load_telemetry("data/flight_data.csv")

    report = generate_flight_report(data)

    print("\nUAV FLIGHT INTELLIGENCE REPORT")
    print("==============================")

    print("\nFLIGHT STATISTICS")

    for metric, value in report["statistics"].items():
        print(f"{metric}: {value:.2f}")

    print("\nFLIGHT WARNINGS")

    for timestamp, warning in report["warnings"]:
        print(timestamp, "-", warning)

    print("\nSTATISTICAL ANOMALIES")

    if report["anomalies"].empty:
        print("No anomalies detected.")
    else:
        print(report["anomalies"].to_string(index=False))

    save_anomaly_report(
        report["anomalies"],
        "outputs/anomaly_report.csv"
    )

    create_flight_visualisation(
        data,
        "outputs/flight_analysis.png"
    )

    print("\nFlight report generated successfully.")


if __name__ == "__main__":
    main()
