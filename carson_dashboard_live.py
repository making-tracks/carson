import subprocess
from pathlib import Path

import pandas as pd
import streamlit as st

folder = Path(__file__).resolve().parent

units = {
    "temperature": "°C",
    "humidity": "%",
    "pressure": "hPa",
    "noise": "uncalibrated",
    "pm1": "µg/m³",
    "pm2_5": "µg/m³",
    "pm10": "µg/m³"
}

st.set_page_config(
    page_title="Carson | Meadow Institute",
    layout="wide"
)

st.title("Carson")
st.caption("Meadow Institute · Environmental monitoring · UTC")

if st.button("Refresh data"):
    try:
        subprocess.run(
            ["systemctl", "--user", "start",
             "carson-export.service"],
            check=True,
            timeout=30
        )
        st.success("Data refreshed")
    except (subprocess.SubprocessError, OSError):
        st.warning("Export failed. Showing last available data.")

readings = pd.read_csv(folder / "carson_wireless.csv")

readings["timestamp"] = pd.to_datetime(
    readings["timestamp"], utc=True
)

readings = readings.sort_values("timestamp")

st.metric("Observations", len(readings))

st.write("Latest measurement:", readings["timestamp"].iloc[-1])

sensor = st.selectbox("Measurement", list(units))

st.metric(
    f"Latest {sensor}",
    f"{readings[sensor].iloc[-1]} {units[sensor]}"
)

import altair as alt

readings["measurement_time"] = readings["timestamp"].dt.strftime(
    "%d %b %Y, %H:%M:%S UTC"
)

chart = alt.Chart(readings).mark_line(point=True).encode(
    x=alt.X("timestamp:T", title="Time (UTC)",
            scale=alt.Scale(type="utc")),
    y=alt.Y(f"{sensor}:Q", title=f"{sensor} ({units[sensor]})"),
    tooltip=[
        alt.Tooltip("measurement_time:N", title="Time"),
        alt.Tooltip(f"{sensor}:Q", title=sensor)
    ]
)

st.altair_chart(chart)
st.dataframe(readings, hide_index=True)
