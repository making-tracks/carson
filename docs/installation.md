
# Installation guide

## Introduction

Carson is a self-hosted environmental monitoring system
developed using a Pimoroni Enviro Urban board and a
Raspberry Pi server.

The system receives environmental observations, preserves
the original data, converts the observations into a CSV
and presents them through an interactive dashboard.

This guide describes the approach used at the Meadow
Institute. It has been developed and tested with Enviro
Urban. Compatibility with other Enviro models has not
yet been established.

## 1. Requirements

- Pimoroni Enviro Urban
- Raspberry Pi running Linux with systemd
- Python 3 with virtual environment support
- A local Wi-Fi network
- A computer or phone with a web browser

The Raspberry Pi server must remain available to receive
measurements from the Enviro board.

## 2. Prepare the Enviro board

Follow the official instructions for configuring the
board:

[Pimoroni Enviro GitHub repository](https://github.com/pimoroni/enviro)

This project uses Pimoroni's existing firmware and its
custom HTTP upload facility.


## 3. Prepare the Raspberry Pi server

Download the Carson project files from GitHub and place
them in a directory called `carson` in your home folder.

Enter that directory:

```bash
cd "$HOME/carson"
```

Identify the server's network address:

```bash
hostname -I
```

Throughout this guide, replace `SERVER_LAN_IP` with the
server's actual local IPv4 address.

A reserved local IP address is recommended for reliable
access.

## 4. Prepare the Python environment

Create a virtual environment:

```bash
python3 -m venv .venv
```

Install the dashboard libraries:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

A virtual environment keeps the dashboard's Python
libraries separate from the operating system's Python
environment.

## 5. Test the receiver

Start the receiver manually:

```bash
python3 -u carson_receiver.py SERVER_LAN_IP
```

The receiver listens on port 8765.

From another terminal or a browser on the same local
network, visit:

```text
http://SERVER_LAN_IP:8765/health
```

Expected response:

```text
Carson receiver ready
```

This confirms that the receiver is available before
configuring the Enviro board to send readings.

## 6. Configure the upload destination

Using Pimoroni's configuration guidance, configure
the Enviro board's custom HTTP upload endpoint:

```text
http://SERVER_LAN_IP:8765/carson
```

Allow the board to take and transmit a measurement.

The receiver stores measurements in:

```text
carson_incoming.jsonl
```

This is the original scientific record.

From a separate terminal, entered into the Carson
directory, inspect the latest observation:

```bash
tail -n 1 carson_incoming.jsonl
```

## 7. Test the exporter

Once readings have arrived, run:

```bash
python3 carson_export.py
```

The exporter reads the original observations and creates:

```text
carson_wireless.csv
```

Inspect the beginning and end of the table:

```bash
head -n 3 carson_wireless.csv
tail -n 3 carson_wireless.csv
```

The CSV is a derived table. It can be recreated from the
original JSONL file.

The exporter creates a temporary file before replacing
the existing CSV, reducing the risk of the dashboard
reading an incomplete table.

## 8. Test the dashboard

Start the dashboard manually:

```bash
.venv/bin/python -m streamlit run carson_dashboard_live.py --server.address SERVER_LAN_IP --server.port 8501 --server.headless true
```

On a computer or phone connected to the local network,
open:

```text
http://SERVER_LAN_IP:8501
```

The dashboard should display the available measurements,
their timestamps and interactive graphs.

Stop the manually launched dashboard and receiver using
Control + C in their respective terminals before
activating their corresponding services.

## 9. Install the automation definitions

The `services` directory contains four systemd templates.

| File | Purpose |
|---|---|
| carson-receiver.service | Continuous data receiver |
| carson-export.service | Converts observations to CSV |
| carson-export.timer | Schedules data conversion |
| carson-dashboard.service | Hosts the dashboard |

These instructions assume a new installation. If matching
services already exist, inspect them before replacing them.

From the Carson directory:

```bash
mkdir -p "$HOME/.config/systemd/user"
cp services/*.service services/*.timer "$HOME/.config/systemd/user/"
```

Edit the installed receiver and dashboard definitions
to replace `SERVER_LAN_IP` with the actual server address.

The templates assume the project is installed in
`~/carson`. Adjust the working directories if necessary.

Check the service definitions:

```bash
systemd-analyze --user verify "$HOME"/.config/systemd/user/carson-*
```

If there are no errors, reload the service manager:

```bash
systemctl --user daemon-reload
```

Allow user services to operate without an active login:

```bash
sudo loginctl enable-linger "$(whoami)"
```

This may require administrative permission.

## 10. Activate the services

Start and enable the receiver:

```bash
systemctl --user enable --now carson-receiver.service
```

Start and enable the export timer:

```bash
systemctl --user enable --now carson-export.timer
```

Start and enable the dashboard:

```bash
systemctl --user enable --now carson-dashboard.service
```

The export service itself does not need to be enabled
separately because it is activated by the timer.

## 11. Confirm that automation is working

Inspect the receiver:

```bash
systemctl --user status carson-receiver.service --no-pager
```

Inspect the export schedule:

```bash
systemctl --user list-timers --all --no-pager
```

Inspect the most recent export:

```bash
systemctl --user status carson-export.service --no-pager
```

A successful one-shot exporter may show as inactive
between scheduled runs. Look for status=0/SUCCESS.

Inspect the dashboard:

```bash
systemctl --user status carson-dashboard.service --no-pager
```

Disconnect your SSH session and open the dashboard
from another device connected to your home network.

Confirm that new observations continue to appear.

## 12. Working with the dashboard

The dashboard reads the most recently generated CSV.

The Refresh data button requests an immediate export
through systemd. This keeps exports managed by the
same service and avoids overlapping manual exports.

Refreshing the dashboard does not wake the Enviro
board or request a new measurement.

Sampling, wireless uploading and displaying observations
are three separate processes.

## Security and data preservation

The receiver and dashboard are intended for use on a
trusted local network.

Do not forward their ports to the public internet.
The current implementation does not include authentication.

Keep Wi-Fi credentials, private configuration files,
device identifiers and personal data out of GitHub.

Preserve and back up the original JSONL observations.

## Current limitations

- Tested with Enviro Urban only.
- Temperature calibration remains future work.
- Noise measurements have not been calibrated to decibels.
- Battery life and outdoor deployment require further testing.
- Automatic restart following a full reboot has been
  configured but still requires verification.

This guide reflects the working Meadow Institute
configuration. A completely fresh installation using the
generalised service templates remains to be tested.

## Acknowledgements

This project builds on the existing hardware and firmware
developed by Pimoroni.

[Official Pimoroni Enviro repository](https://github.com/pimoroni/enviro)
