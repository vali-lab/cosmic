import asyncio
from cosmic.core import CosmicCore

async def main():
    core = CosmicCore()
    core.load_agents()
    await core.run()

if __name__ == "__main__":
    asyncio.run(main())
