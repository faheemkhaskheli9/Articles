import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def inspect_run(run_id: str):
    server = Path(__file__).with_name("server.py")
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            catalog = await session.list_tools()
            result = await session.call_tool("get_training_status", {"run_id": run_id})
            return catalog.tools, result


if __name__ == "__main__":
    catalog, result = asyncio.run(inspect_run("run-42"))
    print("Discovered:", [tool.name for tool in catalog])
    print(result.content[0].text)
