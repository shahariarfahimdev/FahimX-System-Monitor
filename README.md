# ⚡ FAHIM-X System Monitor

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Version](https://img.shields.io/badge/version-1.0.0-00b894) ![Rich](https://img.shields.io/badge/terminal-Rich-blueviolet) ![License](https://img.shields.io/badge/license-MIT-green)

**Real-time hardware insights, directly in your terminal.**

[Launch interactive demo](https://shahariarfahimdev.github.io/FahimX-System-Monitor/) · [Download source](https://github.com/shahariarfahimdev/FahimX-System-Monitor/archive/refs/heads/main.zip)

> The browser demo uses simulated data. Run the Python application locally to monitor actual hardware.

## Features

- Live CPU, RAM and disk utilization
- Color-coded usage bars and one-second updates
- Physical and logical CPU counts, OS and Python information
- Available memory and disk capacity
- Graceful shutdown with Ctrl+C
- Interactive browser simulator with theme and playback controls

## Architecture

```text
Local hardware → Psutil → Python → Rich live terminal
Synthetic metrics → JavaScript → Browser dashboard
```

## Quick start — PowerShell

```powershell
git clone https://github.com/shahariarfahimdev/FahimX-System-Monitor.git
cd FahimX-System-Monitor
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe system_monitor.py
```

On Linux or macOS, use `.venv/bin/python` instead. Press Ctrl+C to stop.

## Technology

Python · Psutil · Rich · HTML · CSS · JavaScript

## Roadmap

- V1: Live terminal monitor and browser simulator
- Future: Process monitoring, network metrics, historical reports and desktop interface

## Author

**Shahariar Fahim** · [GitHub](https://github.com/shahariarfahimdev)

MIT License.
