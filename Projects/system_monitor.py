import sys
import platform
import psutil
import time

from rich.live import Live
from rich.table import Table
from rich.bar import Bar
from rich.console import Console

console = Console()


def usage_color(value):
    if value >= 80:
        return "red"
    elif value >= 60:
        return "yellow"
    return "green"


def create_dashboard():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("C:/")

    table = Table(title="FAHIM-X | Live System Monitor V2")

    table.add_column("Component", style="cyan")
    table.add_column("Information")
    table.add_column("Usage")

    table.add_row("Computer", platform.node(), "")
    table.add_row("OS", platform.system(), "")
    table.add_row("Python", sys.version.split()[0], "")
    table.add_row("Logical CPU Cores", str(psutil.cpu_count()), "")
    table.add_row("Physical CPU Cores", str(psutil.cpu_count(logical=False)), "")

    for name, value in [
        ("CPU", cpu),
        ("RAM", ram.percent),
        ("Disk", disk.percent)
    ]:
        table.add_row(
            name,
            f"[{usage_color(value)}]{value}%[/]",
            Bar(100, 0, value, color=usage_color(value))
        )

    table.add_row("Total RAM", f"{ram.total / 1024**3:.2f} GB", "")
    table.add_row("Available RAM", f"{ram.available / 1024**3:.2f} GB", "")
    table.add_row("Free Disk", f"{disk.free / 1024**3:.2f} GB", "")
    table.add_row("Status", "[bold green]ONLINE[/]", "")

    return table


psutil.cpu_percent()

try:
    with Live(create_dashboard(), refresh_per_second=2) as live:
        while True:
            time.sleep(1)
            live.update(create_dashboard())

except KeyboardInterrupt:
    console.print("\nSystem Monitor stopped.", style="yellow")