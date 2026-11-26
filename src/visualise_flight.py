import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def create_flight_visualisation(data, output_path):
    """Generate and save UAV flight graphs."""

    fig, axes = plt.subplots(3, 1, figsize=(10, 12))

    axes[0].plot(data["timestamp"], data["altitude_m"], marker="o")
    axes[0].set_title("UAV Flight Altitude")
    axes[0].set_ylabel("Altitude (m)")
    axes[0].grid(True)

    axes[1].plot(data["timestamp"], data["speed_mps"], marker="o")
    axes[1].set_title("UAV Flight Speed")
    axes[1].set_ylabel("Speed (m/s)")
    axes[1].grid(True)

    axes[2].plot(data["timestamp"], data["battery_pct"], marker="o")
    axes[2].set_title("UAV Battery Level")
    axes[2].set_ylabel("Battery (%)")
    axes[2].set_xlabel("Flight Time")
    axes[2].grid(True)

    plt.tight_layout()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def main():
    data = pd.read_csv("data/flight_data.csv")

    create_flight_visualisation(
        data,
        "outputs/flight_analysis.png"
    )

    print("Flight visualisation saved successfully.")


if __name__ == "__main__":
    main()
