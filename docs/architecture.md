
# Carson | System architecture

## Overview

Carson is designed around a modular architecture in which
measurement, transmission, storage, data processing and
visualisation are separate activities.

This allows individual components to be developed or
replaced without having to redesign the entire system.

The same architectural principles will inform future
environmental monitoring projects at the Meadow Institute.

## System overview

```mermaid
flowchart TD
    Carson["Carson - Pimoroni Enviro Urban"]

    subgraph Grace["Amazing Grace - Raspberry Pi server"]
        Receiver["Python HTTP receiver"]
        Raw[("Original JSONL observations")]
        Exporter["Python CSV exporter"]
        CSV[("Processed CSV data")]
        Timer["Systemd timer - every five minutes"]
        Dashboard["Streamlit dashboard"]

        Receiver --> Raw
        Raw --> Exporter
        Exporter --> CSV
        CSV --> Dashboard
        Timer -.-> Exporter
    end

    Carson -->|HTTP POST| Receiver

    Dashboard --> Computer["Computer browser"]
    Dashboard --> Phone["Phone browser"]
```

Solid arrows represent the movement of environmental
data. The dashed arrow represents the timer activating
the exporter.

## Responsibilities of each component

| Component | Responsibility |
|---|---|
| Enviro Urban | Measures environmental conditions |
| HTTP receiver | Accepts incoming sensor messages |
| JSONL record | Preserves the original observations |
| Exporter | Organises readings into a CSV table |
| Timer | Schedules data processing |
| Dashboard | Presents the data interactively |
| Browser | Allows the researcher to explore observations |

## The three clocks

Measurement, wireless transmission and data processing
do not have to occur at the same frequency.

```mermaid
flowchart TD
    A["Measurement clock"] --> B["Carson takes a reading"]
    C["Upload schedule"] --> D["Carson transmits observations"]
    E["Export timer"] --> F["Amazing Grace updates the CSV"]

    B -->|Stored observations| D
    D -->|Received messages| F
```

During initial testing, Carson takes measurements every
fifteen minutes, while Amazing Grace exports received
observations every five minutes.

Future work will investigate whether Carson can transmit
less frequently to conserve battery power.

Changing the server's export frequency does not change
the sensor's measurement or transmission frequency.

## Data preservation

The system distinguishes between original scientific
observations and processed data.

```mermaid
flowchart LR
    A[("Original JSONL")] --> B["Exporter"]
    B --> C["Temporary CSV"]
    C --> D[("Completed CSV")]
    D --> E["Dashboard"]
```

The JSONL file is the original scientific record.

The CSV can be recreated from this record whenever
necessary.

The exporter prepares a temporary CSV before replacing
the existing CSV. This reduces the risk of the dashboard
reading an incomplete dataset.

## Automation using systemd

```mermaid
flowchart TD
    Systemd["Linux systemd service manager"]

    Systemd --> Receiver["Receiver service"]
    Systemd --> Timer["Export timer"]
    Systemd --> Dashboard["Dashboard service"]

    Timer --> Exporter["One-shot export service"]
```

The receiver and dashboard operate continuously.

The exporter operates as a one-shot service, completing
its task and then stopping until it is needed again.

User lingering is enabled so that the server's services
can operate independently of an open SSH connection.

## Refreshing the dashboard

The Refresh data button provides an additional route to
requesting an export.

```mermaid
sequenceDiagram
    participant B as Browser
    participant D as Dashboard
    participant S as Systemd
    participant E as Exporter
    participant R as JSONL record
    participant C as CSV file

    B->>D: Refresh data
    D->>S: Start export service
    S->>E: Run exporter
    E->>R: Read available observations
    E->>C: Replace completed CSV
    E-->>S: Export complete
    S-->>D: Service finishes
    D->>C: Read updated CSV
    D-->>B: Display updated charts
```

This sequence does not involve sending a request to the
Enviro board.

The dashboard can only display observations that have
already arrived at the server.

## Why this architecture?

Separating the different responsibilities has several
advantages:

- The original scientific observations are preserved.
- The dashboard can be changed without modifying the
  data receiver.
- Measurement and upload frequencies can be adjusted
  independently of data visualisation.
- Individual services can be investigated or restarted.
- Additional sensors and analytical programmes can
  eventually be incorporated.

## Network boundary

The receiver and dashboard are intended to operate on a
trusted local network.

The receiver listens on port 8765 and the dashboard on
port 8501.

Neither service currently provides its own authentication,
and neither should be exposed directly to the public
internet.

## Future architecture

Carson represents an initial working example of a
modular environmental monitoring system.

The experience gained through this project will inform
Simpson, a broader environmental monitoring project
planned at the Meadow Institute.

The intention is to extend the architecture gradually,
while retaining the ability to investigate and understand
each component of the system independently.
