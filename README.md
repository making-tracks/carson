# Carson
A self-hosted environmental monitoring system for Pimoroni Enviro using a Raspberry Pi server, Python, systemd and Streamlit. A beginner's learning journey.

# Carson | Meadow Institute

## Documentation

- [System architecture](docs/architecture.md)
- [Installation guide](docs/installation.md)
- [Troubleshooting guide](docs/troubleshooting.md)
- [My learning log](LEARNING_LOG.md)

## About Carson

Carson is a self-hosted environmental monitoring project
using a Pimoroni Enviro Urban board and a Raspberry Pi
server named Amazing Grace.

The project brings together environmental science,
electronics, Python programming and Linux system
administration.

## Why Carson?

Carson is named in honour of Rachel Carson (1907–1964),
the American marine biologist, writer and environmentalist.

Her book *Silent Spring*, published in 1962, drew attention
to the environmental consequences of pesticide use and
helped shape the modern environmental movement.

Her work demonstrated the importance of careful scientific
observation, the interconnectedness of living systems
and our responsibility to understand the environment
around us.

Naming this environmental monitoring project after Rachel
Carson continues my Meadow Institute tradition of
celebrating women whose contributions to science have
helped change our understanding of the world.

## Building on existing work

Carson uses the hardware and firmware developed by
Pimoroni.

The official [Pimoroni Enviro repository](https://github.com/pimoroni/enviro)
provides firmware, configuration guidance and hardware
documentation.

My project explores how the Enviro board can be integrated
into an independently hosted environmental monitoring
system.

## How it works

- Carson measures and transmits environmental data.
- Amazing Grace receives and stores the original readings.
- Python converts the readings into a CSV file.
- Systemd automates the receiver, exporter and dashboard.
- Streamlit presents the data through a web browser.

## A learning journey

This project is part of my exploration of Python,
electronics, Linux and environmental monitoring.

The learning log records the process, including the
mistakes, troubleshooting and discoveries that helped
me understand how the system works.

## Future developments

- Sensor calibration
- Environmental event logging
- Battery life and power optimisation
- Outdoor deployment
- Integration with a wider environmental monitoring system

## Project status

- [x] Wireless data collection
- [x] Raspberry Pi receiver
- [x] Automatic CSV export
- [x] Interactive dashboard
- [x] Data quality and descriptive statistics
- [x] Recording interval analysis script
- [ ] Independent temperature comparison
- [ ] Sensor calibration
- [ ] Power optimisation
- [ ] Outdoor deployment
