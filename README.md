<div align="center">

# ⚡ FAHIM-X System Monitor

**Real-time hardware insights. A clean terminal. An interactive web experience.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Version](https://img.shields.io/badge/version-1.0.0-00b894) ![Rich](https://img.shields.io/badge/terminal-Rich-blueviolet) ![License](https://img.shields.io/badge/license-MIT-green)

[![Interactive demo](https://img.shields.io/badge/Launch-Interactive%20Demo-087c60?style=for-the-badge)](https://shahariarfahimdev.github.io/FahimX-System-Monitor/)
[![Download](https://img.shields.io/badge/Download-Source-3776AB?style=for-the-badge)](https://github.com/shahariarfahimdev/FahimX-System-Monitor/archive/refs/heads/main.zip)

![Illustrative simulated dashboard preview](assets/preview.svg)

</div>

## Overview

A lightweight Python developer utility for tracking CPU, memory and disk usage in real time, paired with an interactive browser simulator.

> The web demo uses synthetic metrics, not your actual hardware. Run the Python application locally for real measurements.

## Features

| Local terminal | Interactive browser |
|---|---|
| Real CPU, RAM and disk utilization | Simulated live charts |
| Physical and logical CPU counts | Start, pause and reset |
| OS and Python information | Dark and light themes |
| Available memory and free disk space | Performance warnings |
| Color-coded bars and Ctrl+C shutdown | Python source viewer and downloads |

## Architecture

```text
Local hardware → Psutil → Python → Rich live terminal
Synthetic metrics → JavaScript → Browser dashboard
```

## Quick start — Windows PowerShell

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

## Version history and roadmap

- **V1.0.0:** Live terminal monitor and browser simulator.
- Future: Process monitoring, network metrics, historical reports and desktop interface.

## Author

**Shahariar Fahim** · [GitHub](https://github.com/shahariarfahimdev)

Licensed under the [MIT License](LICENSE).
