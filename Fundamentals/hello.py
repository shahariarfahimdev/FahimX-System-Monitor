import sys

from rich.console import Console

console = Console()

console.print("Welcome, Shahariar Fahim!", style="bold cyan")
console.print("Python Development Environment", style="bold green")
console.print(f"Python Version: {sys.version}")
console.print("System Status: ONLINE", style="bold green")