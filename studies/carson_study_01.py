import pandas
from pathlib import Path

csv_path = Path.home() / "Desktop" / "carson_wireless.csv"
data = pandas.read_csv(csv_path)

head = data.head()
print(f"\nFirst five observations:\n{head}")
shape = data.shape
print(f"\nNumber of observations: {shape[0]}")
print(f"\nNumber of variables: {shape[1]}")
columns = data.columns
print(f"\nColumn headings: \n{columns}")
types = data.dtypes
print(f"\nVariable data types:\n{types}")
rounding = {
    "temperature": 2,
    "humidity": 2,
    "pressure": 2,
    "noise": 3,
    "pm1": 2,
    "pm2_5": 2,
    "pm10": 2
}
descriptive_stats = data.describe()
print(f"\nDescriptive statistics:\n{descriptive_stats.round(rounding)}")
missing_data = data.isna().sum()
print(f"\nMissing data:\n{missing_data}")
duplicate_times = data["timestamp"].duplicated().sum()
print(f"\nDuplicate timestamps: {duplicate_times}")
print(f"Duplicate rows: {data.duplicated().sum()}")
