import pandas as pd
import pytest
import src.analyse_flight as flight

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
