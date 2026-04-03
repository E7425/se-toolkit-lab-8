"""MCP stdio server for observability tools."""

import asyncio
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import AsyncIterator

from mcp.server import Server
from mcp.types import Tool, TextContent

from .observability import VictoriaLogsClient, VictoriaTracesClient
from .tools import TOOL_SPECS, TOOLS_BY_NAME


@dataclass
class AppContext:
    logs_client: VictoriaLogsClient
    traces_client: VictoriaTracesClient


@asynccontextmanager
async def server_lifespan(server: Server) -> AsyncIterator[AppContext]:
    """Initialize observability clients on startup."""
    logs_client = VictoriaLogsClient()
    traces_client = VictoriaTracesClient()
    try:
        yield AppContext(logs_client=logs_client, traces_client=traces_client)
    finally:
        pass


app = Server("mcp-observability", lifespan=server_lifespan)


@app.list_tools()
async def list_tools() -> list[Tool]:
    """Return all observability tools."""
    return TOOL_SPECS


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Handle tool calls for observability."""
    import json

    if name not in TOOLS_BY_NAME:
        return [TextContent(type="text", text=f"Unknown tool: {name}")]

    ctx = app.request_context.lifespan_context
    handler = TOOLS_BY_NAME[name]
    try:
        result = await handler(ctx, arguments)
        return [TextContent(type="text", text=json.dumps(result, indent=2, ensure_ascii=False))]
    except Exception as e:
        return [TextContent(type="text", text=f"Error calling {name}: {e}")]


def main():
    """Run the MCP server."""
    from mcp.server.stdio import stdio_server

    async def run():
        async with stdio_server() as streams:
            await app.run(
                streams[0],
                streams[1],
                app.create_initialization_options(),
            )

    asyncio.run(run())


if __name__ == "__main__":
    main()
