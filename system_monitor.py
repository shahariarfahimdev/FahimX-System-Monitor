import sys
import platform
import time
from pathlib import Path
import psutil
from rich.live import Live
from rich.table import Table
from rich.bar import Bar
from rich.console import Console

console = Console()

def usage_color(value):
    return "red" if value >= 80 else "yellow" if value >= 60 else "green"

def create_dashboard():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage(Path.home().anchor)
    table = Table(title="FAHIM-X | Live System Monitor V1.0.0")
    for column in ("Component", "Information", "Usage"):
        table.add_column(column)
    for name, value in [("Computer", platform.node()), ("OS", platform.system()), ("Python", sys.version.split()[0]), ("Logical CPU Cores", psutil.cpu_count()), ("Physical CPU Cores", psutil.cpu_count(logical=False))]:
        table.add_row(name, str(value), "")
    for name, value in [("CPU", cpu), ("RAM", ram.percent), ("Disk", disk.percent)]:
        table.add_row(name, f"[{usage_color(value)}]{value}%[/]", Bar(100, 0, value, color=usage_color(value)))
    for name, value in [("Total RAM", ram.total), ("Available RAM", ram.available), ("Free Disk", disk.free)]:
        table.add_row(name, f"{value / 1024**3:.2f} GB", "")
    table.add_row("Status", "[bold green]ONLINE[/]", "")
    return table

def main():
    psutil.cpu_percent()
    try:
        with Live(create_dashboard(), refresh_per_second=2) as live:
            while True:
                time.sleep(1)
                live.update(create_dashboard())
    except KeyboardInterrupt:
        console.print("System Monitor stopped.", style="yellow")

if __name__ == "__main__":
    main()
