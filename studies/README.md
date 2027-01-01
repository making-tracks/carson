# Carson studies | 1 January 2027

## Running the reports

Use Python 3 with pandas on a computer. Copy **carson_wireless.csv** to your Desktop and run each script in Thonny using local Python. If you keep the export elsewhere, change `csv_path` at the top of each script. Both scripts read the file without changing it.

## [01 · Data quality and descriptive statistics](carson_study_01.py)

The New Year's Day export contained 751 observations and eight columns. The first reading was taken at 13:26:26 UTC on Christmas Eve. I found no missing values or duplicate rows. The report also checks for repeated timestamps.

The seven measurements are temperature, humidity, pressure, noise, PM1, PM2.5 and PM10. I kept three decimal places for noise in the summary because rounding to two hid the variation in the first sample. The calculations use the original values.

## [02 · Recording intervals](carson_study_02.py)

I pressed Carson's button during testing. For this export I treated the first four observations as commissioning data. **Check this assumption before using another export.** The script expects the same starting rows in chronological order and a 15-minute schedule.

| Routine monitoring | Result |
| --- | --- |
| First reading (UTC) | 24 December 2026, 13:45:09 |
| Last reading (UTC) | 1 January 2027, 08:15:09 |
| Elapsed time | 7 days, 18 hours, 30 minutes |
| Observations | 747 |
| Expected and observed interval counts | 746 each |

The counts agree. A short interval could still offset a long one. The script checks each gap against 900 seconds with a provisional tolerance of five seconds either way. It lists exceptions by the timestamp at the end of the gap.

In the earlier 85-row export, all 80 routine intervals were exactly 900 seconds. That result applies to the first 20 hours. The full export's interval distribution remains to be documented.

## 03 · Temperature comparison (planned)

Once the Govee H5075 arrives, I plan to compare simultaneous readings in the same room, at the same height, after both instruments have stabilised. I will record the difference as Carson minus Govee in °C and examine how it varies over time. The Govee provides an independent comparison with its own measurement uncertainty.

When the Adafruit SHT45 and 200 mm Qwiic cable arrive, I can compare all three sensors and investigate whether moving the sensing element away from the board affects the readings. I have made no temperature correction.

