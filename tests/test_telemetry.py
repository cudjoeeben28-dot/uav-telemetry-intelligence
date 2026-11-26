import pandas as pd
import pytest
import src.analyse_flight as flight
import src.detect_anomalies as anomaly
import src.flight_report as combined
from src.flight_report import generate_flight_report
from src.visualise_flight import create_flight_visualisation
from src.detect_anomalies import detect_anomalies, save_anomaly_report
from src.analyse_flight import (
    load_telemetry,
    analyse_telemetry,
    generate_report
)


def test_generate_report():
    data = pd.DataFrame({
        "altitude_m": [10, 20, 30],
        "speed_mps": [2, 4, 6],
        "battery_pct": [100, 90, 80]
    })

    report = generate_report(data)

    assert report["average_altitude"] == 20
    assert report["maximum_speed"] == 6
    assert report["minimum_battery"] == 80
    assert report["average_speed"] == 4


def test_detect_low_battery():
    data = pd.DataFrame({
        "timestamp": ["18:00:00"],
        "altitude_m": [50],
        "speed_mps": [10],
        "battery_pct": [18],
        "pitch_deg": [5]
    })

    warnings = analyse_telemetry(data)

    assert ("18:00:00", "LOW BATTERY") in warnings


def test_detect_high_speed():
    data = pd.DataFrame({
        "timestamp": ["18:00:10"],
        "altitude_m": [50],
        "speed_mps": [23],
        "battery_pct": [90],
        "pitch_deg": [5]
    })

    warnings = analyse_telemetry(data)

    assert ("18:00:10", "HIGH SPEED") in warnings


def test_load_telemetry_rejects_missing_columns(tmp_path):
    file_path = tmp_path / "invalid.csv"

    pd.DataFrame({
        "timestamp": ["18:00:00"],
        "altitude_m": [50]
    }).to_csv(file_path, index=False)

    with pytest.raises(ValueError, match="Missing columns"):
        load_telemetry(file_path)

def test_detect_high_altitude_and_pitch():
    data = pd.DataFrame({
        "timestamp": ["18:00:20"],
        "altitude_m": [130],
        "speed_mps": [10],
        "battery_pct": [90],
        "pitch_deg": [18]
    })

    warnings = analyse_telemetry(data)

    assert ("18:00:20", "HIGH ALTITUDE") in warnings
    assert ("18:00:20", "HIGH PITCH") in warnings


def test_load_valid_telemetry(tmp_path):
    file_path = tmp_path / "flight.csv"

    data = pd.DataFrame({
        "timestamp": ["18:00:00"],
        "altitude_m": [50],
        "speed_mps": [10],
        "battery_pct": [90],
        "pitch_deg": [5]
    })

    data.to_csv(file_path, index=False)

    loaded_data = load_telemetry(file_path)

    assert len(loaded_data) == 1
    assert loaded_data["altitude_m"].iloc[0] == 50


def test_main_generates_report(monkeypatch, capsys):
    data = pd.DataFrame({
        "timestamp": ["18:00:00"],
        "altitude_m": [130],
        "speed_mps": [23],
        "battery_pct": [18],
        "pitch_deg": [18]
    })

    monkeypatch.setattr(
        flight, "load_telemetry", lambda file_path: data
    )

    flight.main()

    output = capsys.readouterr().out

    assert "UAV FLIGHT REPORT" in output
    assert "HIGH SPEED" in output
    assert "HIGH ALTITUDE" in output
    assert "HIGH PITCH" in output
    assert "LOW BATTERY" in output

def test_load_telemetry_rejects_empty_file(tmp_path):
    file_path = tmp_path / "empty.csv"

    pd.DataFrame(columns=[
        "timestamp",
        "altitude_m",
        "speed_mps",
        "battery_pct",
        "pitch_deg"
    ]).to_csv(file_path, index=False)

    with pytest.raises(ValueError, match="telemetry file is empty"):
        load_telemetry(file_path)

def test_detect_anomalies():
    data = pd.DataFrame({
        "timestamp": [
            "18:00:00",
            "18:00:10",
            "18:00:20",
            "18:00:30",
            "18:00:40",
            "18:00:50"
        ],
        "altitude_m": [50, 50, 50, 50, 50, 50],
        "speed_mps": [5, 5, 5, 5, 5, 50],
        "battery_pct": [100, 100, 100, 100, 100, 100],
        "pitch_deg": [5, 5, 5, 5, 5, 5]
    })

    anomalies = detect_anomalies(data)

    assert len(anomalies) == 1
    assert anomalies.iloc[0]["parameter"] == "speed_mps"
    assert anomalies.iloc[0]["observed_value"] == 50


def test_save_anomaly_report(tmp_path):
    anomalies = pd.DataFrame({
        "timestamp": ["18:00:50"],
        "parameter": ["speed_mps"],
        "observed_value": [23.0],
        "z_score": [2.32],
        "threshold": [2.0]
    })

    output_path = tmp_path / "reports" / "anomalies.csv"

    save_anomaly_report(anomalies, output_path)

    assert output_path.exists()

    saved_data = pd.read_csv(output_path)

    assert len(saved_data) == 1
    assert saved_data.iloc[0]["parameter"] == "speed_mps"

def test_anomaly_main(monkeypatch, capsys, tmp_path):

    data = pd.DataFrame({
        "timestamp": ["18:00:00"],
        "altitude_m": [50],
        "speed_mps": [10],
        "battery_pct": [90],
        "pitch_deg": [5]
    })

    monkeypatch.setattr(
        anomaly.pd,
        "read_csv",
        lambda path: data
    )

    output_path = tmp_path / "anomaly_report.csv"

    monkeypatch.setattr(
        anomaly,
        "save_anomaly_report",
        lambda anomalies, path: anomalies.to_csv(
            output_path, index=False
        )
    )

    anomaly.main()

    output = capsys.readouterr().out

    assert "UAV ANOMALY DETECTION REPORT" in output
    assert "Total anomalies detected: 0" in output
    assert output_path.exists()

def test_create_flight_visualisation(tmp_path):

    data = pd.DataFrame({
        "timestamp": ["18:00:00", "18:00:10"],
        "altitude_m": [10, 50],
        "speed_mps": [5, 10],
        "battery_pct": [100, 90]
    })

    output_path = tmp_path / "flight_analysis.png"

    create_flight_visualisation(data, output_path)

    assert output_path.exists()
    assert output_path.stat().st_size > 0

def test_generate_flight_report():

    data = pd.DataFrame({
        "timestamp": [
            "18:00:00",
            "18:00:10",
            "18:00:20",
            "18:00:30",
            "18:00:40",
            "18:00:50"
        ],
        "altitude_m": [10, 20, 30, 40, 50, 125],
        "speed_mps": [5, 6, 7, 8, 9, 23],
        "battery_pct": [100, 95, 90, 85, 80, 18],
        "pitch_deg": [2, 3, 4, 5, 6, 18]
    })

    report = generate_flight_report(data)

    assert "statistics" in report
    assert "warnings" in report
    assert "anomalies" in report

    assert report["statistics"]["maximum_speed"] == 23

    assert len(report["warnings"]) > 0
    assert not report["anomalies"].empty

def test_combined_report_main(monkeypatch, capsys):

    data = pd.DataFrame({
        "timestamp": ["18:00:00"],
        "altitude_m": [50],
        "speed_mps": [10],
        "battery_pct": [90],
        "pitch_deg": [5]
    })

    monkeypatch.setattr(
        combined,
        "load_telemetry",
        lambda path: data
    )

    monkeypatch.setattr(
        combined,
        "save_anomaly_report",
        lambda anomalies, path: None
    )

    monkeypatch.setattr(
        combined,
        "create_flight_visualisation",
        lambda data, path: None
    )

    combined.main()

    output = capsys.readouterr().out

    assert "UAV FLIGHT INTELLIGENCE REPORT" in output
    assert "FLIGHT STATISTICS" in output
    assert "FLIGHT WARNINGS" in output
    assert "STATISTICAL ANOMALIES" in output
    assert "Flight report generated successfully." in output
