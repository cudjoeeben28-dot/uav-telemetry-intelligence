import pandas as pd
from pathlib import Path


def detect_anomalies(data, threshold=2.0):
    """Identify unusual UAV telemetry readings using Z-scores."""

    metrics = [
        "altitude_m",
        "speed_mps",
        "battery_pct",
        "pitch_deg"
    ]

    anomalies = []

    for metric in metrics:

        mean = data[metric].mean()
        std = data[metric].std(ddof=0)

        if std == 0:
            continue

        z_scores = (data[metric] - mean) / std

        for index, z_score in z_scores.items():

            if abs(z_score) > threshold:

                anomalies.append({
                    "timestamp": data.loc[index, "timestamp"],
                    "parameter": metric,
                    "observed_value": data.loc[index, metric],
                    "z_score": round(z_score, 2),
                    "threshold": threshold
                })

    return pd.DataFrame(
        anomalies,
        columns=[
            "timestamp",
            "parameter",
            "observed_value",
            "z_score",
            "threshold"
        ]
    )


def save_anomaly_report(anomalies, output_path):
    """Save detected anomalies to a CSV file."""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    anomalies.to_csv(output_path, index=False)


def main():
    """Run the UAV anomaly detection programme."""

    data = pd.read_csv("data/flight_data.csv")

    anomalies = detect_anomalies(data)

    print("UAV ANOMALY DETECTION REPORT")
    print("----------------------------")

    for _, row in anomalies.iterrows():

        print(
            row["timestamp"],
            row["parameter"],
            row["observed_value"],
            "Z-score:",
            row["z_score"]
        )

    output_path = "outputs/anomaly_report.csv"

    save_anomaly_report(anomalies, output_path)

    print("\nTotal anomalies detected:", len(anomalies))
    print("Anomaly report saved to", output_path)


if __name__ == "__main__":
    main()
