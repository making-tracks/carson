import pandas
from pathlib import Path

# Use a copy of the CSV on the Desktop.
csv_path = Path.home() / "Desktop" / "carson_wireless.csv"
data = pandas.read_csv(csv_path)

# Examine timestamp column

timestamps = data["timestamp"].head()
print(f"\nFirst five observations:\n{timestamps}")

# Converting strings to datetime

data["timestamp"] = pandas.to_datetime(data["timestamp"])
if len(data) < 6 or data["timestamp"].isna().any():
    raise ValueError("Need at least six readings with valid timestamps.")
if not data["timestamp"].is_monotonic_increasing or data["timestamp"].duplicated().any():
    raise ValueError("Check for duplicate or out-of-order timestamps before analysis.")
print(f"\nFirst five observations datetime converted:\n{data['timestamp'].head()}")

# Creating two variables from the timestamp column

start_time = data['timestamp'].min()
end_time = data['timestamp'].max()
print(f"\nStart time: {start_time}")
print(f"\nEnd time: {end_time}")

# Calculating duration for data collection

duration = end_time - start_time
print(f"\nDuration: \n{duration}")

# Convert duration to seconds

duration_seconds = duration.total_seconds()
print(f"\nDuration in seconds: \n{duration_seconds}")

# Calculating interval seconds

interval_seconds = 15 * 60
expected_intervals = duration_seconds/interval_seconds
print(f"\nFull duration in 15-minute units: {expected_intervals:.2f}")

# Calculation actual intervals

actual_intervals = data.shape[0] - 1
print(f"Actual intervals: {actual_intervals}")

# Calculate intervals between consecutive observations

intervals = data["timestamp"].diff()
print(f"\nFirst ten rows of interval data:\n{intervals.head(10)}")

# Exclude the first four commissioning observations

operational_data = data.iloc[4:].copy()

# Calculate operational observations and intervals

operational_observations = operational_data.shape[0]
operational_intervals = operational_observations - 1

print(f"\nOperational observations: {operational_observations}")
print(f"Operational intervals: {operational_intervals}")

# Calculate operational monitoring period

operational_start = operational_data["timestamp"].min()
operational_end = operational_data["timestamp"].max()
operational_duration = operational_end - operational_start

print(f"\nOperational start: {operational_start}")
print(f"Operational end: {operational_end}")
print(f"Operational duration: {operational_duration}")

# Calculate individual recording intervals in seconds

intervals = operational_data["timestamp"].diff().dt.total_seconds()
intervals = intervals.dropna()

# Descriptive statistics for recording intervals

print(f"\nRecording intervals (seconds):\n{intervals.describe().round(2)}")

# Assess adherence to the scheduled 15-minute interval

expected_seconds = interval_seconds
tolerance = 5

on_schedule = intervals.between(
    expected_seconds - tolerance,
    expected_seconds + tolerance
).sum()

early = (intervals < expected_seconds - tolerance).sum()
late = (intervals > expected_seconds + tolerance).sum()

reliability = (on_schedule / operational_intervals) * 100

print("\nTEMPORAL RELIABILITY")
print(f"Scheduled interval: {expected_seconds} seconds")
print(f"Tolerance: ±{tolerance} seconds")
print(f"On schedule: {on_schedule}")
print(f"Early readings: {early}")
print(f"Late readings: {late}")
print(f"Interval adherence: {reliability:.2f}%")

# Identify irregular recording intervals

operational_data["interval_seconds"] = intervals

irregular = operational_data[
    (operational_data["interval_seconds"] - expected_seconds).abs()
    > tolerance
]

print("\nIrregular recording intervals:")
if irregular.empty:
    print("No irregular recording intervals detected.")
else:
    print(irregular[["timestamp", "interval_seconds"]].to_string(index=False))
