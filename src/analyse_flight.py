import pandas as pd

data = pd.read_csv("data/flight_data.csv")

print("UAV FLIGHT REPORT")
print("-----------------")

print("Average altitude:", data["altitude_m"].mean(), "m")
print("Maximum speed:", data["speed_mps"].max(), "m/s")
print("Minimum battery:", data["battery_pct"].min(), "%")

print("\nFlight warnings:")

for index, row in data.iterrows():

    if row["battery_pct"] < 25:
        print(row["timestamp"], "- LOW BATTERY")

    if row["speed_mps"] > 20:
        print(row["timestamp"], "- HIGH SPEED")

    if row["altitude_m"] > 120:
        print(row["timestamp"], "- HIGH ALTITUDE")
    if row["pitch_deg"] > 15:
        print(row["timestamp"], "- HIGH PITCH")
print("Average speed:", data["speed_mps"].mean(), "m/s")
