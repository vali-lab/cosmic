import asyncio
import importlib
from rich.console import Console

console = Console()

class CosmicCore:
    def __init__(self):
        self.agents = {}
        self.state = {}

    def register_agent(self, name: str, agent_class):
        """Enregistre un agent dans le noyau COSMIC."""
        self.agents[name] = agent_class(self)
        console.print(f"[bold green]Agent loaded:[/bold green] {name}")

    def load_agents(self):
        """Charge automatiquement tous les agents du dossier cosmic/agents"""
        import pkgutil
        import cosmic.agents

        for module in pkgutil.iter_modules(cosmic.agents.__path__):
            module_name = module.name
            imported = importlib.import_module(f"cosmic.agents.{module_name}")
            if hasattr(imported, "Agent"):
                self.register_agent(module_name, imported.Agent)

    async def run(self):
        """Boucle principale d'orchestration."""
        console.print("[bold cyan]COSMIC ORCHESTRATOR RUNNING...[/bold cyan]")

        while True:
            for name, agent in self.agents.items():
                if hasattr(agent, "step"):
                    await agent.step()
            await asyncio.sleep(0.5)
