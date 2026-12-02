"""Talk to the eStats MCP server with the official MCP Python SDK.

    pip install mcp            # works with the MCP Python SDK 1.9+ and 2.x
    export ESTATS_API_KEY="est_..."
    python python_client.py

Docs: https://estats.info/developers
"""
import asyncio
import json
import os

from contextlib import asynccontextmanager

from mcp import ClientSession

try:  # MCP Python SDK 2.x: headers go on the HTTP client
    from mcp.client.streamable_http import streamable_http_client
    from mcp.shared._httpx_utils import create_mcp_http_client

    @asynccontextmanager
    async def connect(url, headers):
        async with create_mcp_http_client(headers=headers) as http:
            async with streamable_http_client(url, http_client=http) as streams:
                yield streams[0], streams[1]
except ImportError:  # MCP Python SDK 1.x
    from mcp.client.streamable_http import streamablehttp_client

    @asynccontextmanager
    async def connect(url, headers):
        async with streamablehttp_client(url, headers=headers) as streams:
            yield streams[0], streams[1]

MCP_URL = os.environ.get("ESTATS_MCP_URL", "https://estats.info/mcp")


def field(obj, snake, camel):
    """SDK 2.x uses snake_case attributes (server_info), 1.x camelCase (serverInfo)."""
    return getattr(obj, snake, None) if hasattr(obj, snake) else getattr(obj, camel, None)


async def main():
    headers = {"Authorization": f"Bearer {os.environ['ESTATS_API_KEY']}"}
    async with connect(MCP_URL, headers) as (read, write):
        async with ClientSession(read, write) as session:
            info = await session.initialize()
            server = field(info, "server_info", "serverInfo")
            print("Connected to", server.name, server.version)

            tools = await session.list_tools()
            print(f"{len(tools.tools)} tools:", ", ".join(t.name for t in tools.tools))

            result = await session.call_tool("generate_tags", {"product": "handmade ceramic coffee mug"})
            if field(result, "is_error", "isError"):
                print("Tool error:", result.content[0].text)
            else:
                data = field(result, "structured_content", "structuredContent") or json.loads(result.content[0].text)
                print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
