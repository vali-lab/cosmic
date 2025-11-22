import asyncio
from rich.console import Console

console = Console()

class Agent:
    def __init__(self, core):
        self.core = core
        self.counter = 0

    async def step(self):
        self.counter += 1
        console.print(f"[yellow]Heartbeat agent cycle:[/yellow] {self.counter}")
        await asyncio.sleep(0.2)
