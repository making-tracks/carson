
# Troubleshooting Carson

This guide records problems encountered while developing
Carson, together with the approaches used to investigate
and resolve them.

The aim is to help other beginners understand the problem,
rather than simply provide a command to copy.

## 1. I cannot find my readings

### Possible cause

The receiver is running on a different computer from the
one being searched.

During development, we initially searched the MacBook
when the receiver had already been transferred to the
Raspberry Pi server.

### Investigation

Look at your Terminal prompt to identify which computer
you are communicating with.

Use:

```bash
pwd
```

This displays your current working directory.

On the computer running the receiver, search for the
original data file:

```bash
find "$HOME" -name carson_incoming.jsonl -print 2>/dev/null
```

Once in the correct directory, examine the files:

```bash
ls -lh
```

The modification dates provide useful clues about which
programmes and data files are being updated.

## 2. Terminal displays `dquote>`

### Possible cause

A quotation mark has been opened but not closed.

This can happen when entering directory names containing
spaces.

### Resolution

Press Control + C to cancel the unfinished command.

Check that both quotation marks are present before trying
again.

On a Mac, dragging a file from Finder into Terminal can
help insert its correctly formatted pathname.

Useful Finder shortcuts:

- Option + Command + C: copy the full pathname.
- Shift + Command + G: go directly to a known folder.

## 3. Is the receiver actually running?

Run:

```bash
ps -ef | grep '[c]arson_receiver.py'
```

This searches the running processes for the receiver.

If it is managed by systemd, use:

```bash
systemctl --user status carson-receiver.service --no-pager
```

Look for `active (running)`.

Also test the receiver's health endpoint:

```text
http://SERVER_LAN_IP:8765/health
```

Expected response:

```text
Carson receiver ready
```

Replace SERVER_LAN_IP with the actual local IP address.

A successful health check confirms that the receiver is
listening. It does not, by itself, confirm that new
sensor readings are being delivered.

## 4. The receiver is ready but readings are not arriving

Remember that sampling and uploading are separate events.

An Enviro board may take measurements regularly but
transmit them in batches to conserve battery power.

Examine the latest recorded observations:

```bash
tail -n 3 carson_incoming.jsonl
```

Compare the timestamps with the board's configured
measurement and upload schedules.

Check:

- The board has power.
- The correct upload destination is configured.
- The receiver is listening.
- The board and server can communicate over the network.

Avoid changing firmware or resetting the board until
simpler explanations have been investigated.

## 5. The receiver reports that its address is in use

### Possible cause

Another receiver process is already listening on port
8765.

This may occur when moving from a manually launched
receiver to a systemd-managed service.

### Investigation

```bash
ps -ef | grep '[c]arson_receiver.py'
```

Confirm which process owns the receiver before stopping
anything.

If a manual receiver is running, stop that specific
process before starting its replacement service.

Do not terminate unrelated processes or delete the
scientific data file.

## 6. Python requests additional developer tools on macOS

During development, running `python3` on the Mac prompted
an installation of Apple's command line developer tools.

However, a working Python interpreter was already
available within Thonny.

To investigate:

```bash
which -a python3
```

If Thonny is installed in Applications, its bundled
Python interpreter may be found with:

```bash
find /Applications/Thonny.app -name python3 -print
```

Use the actual interpreter path returned by your own
computer.

The interpreter version and installation directories may
differ between computers.

This illustrates an important distinction between an
installed Python interpreter and the Python executable
that Terminal selects by default.

## 7. A Python library is not recognised

Example:

```text
NameError: name 'csv' is not defined
```

This occurred after editing the exporter. Its first
import statement had accidentally been omitted.

Inspect the beginning of the programme:

```bash
head -n 5 carson_export.py
```

The exporter should import:

```python
import csv
import json
from pathlib import Path
```

A NameError provides a useful clue about a missing or
incorrectly defined name.

Read the traceback, identify the relevant line and
investigate that line before rewriting the programme.

## 8. The dashboard says a library is missing

Check that the dashboard is using the correct virtual
environment.

From the Carson directory:

```bash
.venv/bin/python -c "import pandas, streamlit, altair"
```

If a required library is missing, install the project
requirements:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

Do not install packages into the system Python
unnecessarily, and avoid using sudo pip.

## 9. New readings are arriving but the CSV is not updating

The JSONL file and the CSV serve different purposes.

- JSONL: original scientific record.
- CSV: derived table prepared for analysis.

Compare their modification dates:

```bash
ls -lh carson_incoming.jsonl carson_wireless.csv
```

Compare their latest timestamps:

```bash
tail -n 1 carson_incoming.jsonl
tail -n 1 carson_wireless.csv
```

Check the timer:

```bash
systemctl --user list-timers --all --no-pager
```

Check the exporter:

```bash
systemctl --user status carson-export.service --no-pager
```

Once automation is enabled, request an immediate export
through the service:

```bash
systemctl --user start carson-export.service
```

This avoids running separate copies of the exporter
simultaneously.

## 10. The exporter service appears inactive or dead

The exporter is a one-shot service. It is expected to
start, complete its work and stop.

Look for:

```text
status=0/SUCCESS
```

An inactive exporter with a successful exit status is
not a fault.

The export timer should remain active between runs.

## 11. No journal files were found

During development, this command returned no journal
files:

```bash
journalctl --user -u carson-export.service -n 10 --no-pager
```

This did not mean that the export had failed.

We checked the service status instead:

```bash
systemctl --user status carson-export.service --no-pager
```

This showed that the exporter had successfully completed
its task.

The CSV modification date provided additional evidence.

## 12. The dashboard cannot be opened on another device

Check that the phone or computer is connected to the
same local network as the Raspberry Pi.

Enter the dashboard address directly into the browser's
address bar:

```text
http://SERVER_LAN_IP:8501
```

Do not enter it as a Google search or add a full stop
after the address.

Check the dashboard service:

```bash
systemctl --user status carson-dashboard.service --no-pager
```

Check whether the server's local IP address has changed:

```bash
hostname -I
```

A reserved local IP address is recommended.

Do not open the dashboard port to the public internet
as a troubleshooting measure.

## 13. Changes to a service definition are not taking effect

After editing a systemd service definition, ask the
service manager to reread its instructions:

```bash
systemctl --user daemon-reload
```

Then restart the affected service.

For example:

```bash
systemctl --user restart carson-dashboard.service
```

Restarting the dashboard does not require restarting
the sensor or the receiver.

Check the service status afterwards.

## 14. The measurements do not appear accurate

During initial indoor testing, the temperature appeared
higher than readings from other room thermometers.

The microphone readings were also uncalibrated.

These are scientific questions rather than necessarily
software faults.

Before applying corrections:

- Preserve the original observations.
- Record the conditions under which measurements were made.
- Compare readings systematically.
- Investigate possible sensor and enclosure effects.

Calibration remains a separate part of the Carson
project.

## 15. A useful troubleshooting routine

When something does not work:

1. Identify which computer you are using.
2. Check the working directory.
3. Confirm that the expected files exist.
4. Read the error message carefully.
5. Check whether the relevant programme is running.
6. Change only one thing at a time.
7. Test the result before moving on.
8. Record what happened and what you learnt.

Make backups before editing working programmes.

Avoid deleting original data while trying to resolve
a software problem.

When sharing error messages publicly, remove passwords,
private network details and device identifiers.

## Reflection

Some of the most valuable learning during the Carson
project arose from unexpected problems.

Troubleshooting helped me understand how different
computers, Python interpreters, files, processes and
Linux services work together.

The intention of this guide is to share those
discoveries and help another beginner approach
similar problems with confidence.
