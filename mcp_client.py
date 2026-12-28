from mcp import Client
from mcp import types


class MCPClient:
    def __init__(self, server_url: str):
        self.client = Client(server_url)

    async def list_tools(self) -> list[types.ListToolsResult]:
        result = await self.client.list_tools()
        return result

    async def call_tool(self, tool_name: str, tool_input: dict) -> types.CallToolResult | None:
        result = await self.client.call_tool(tool_name, tool_input)
        return result