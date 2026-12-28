from mcp import Client
from mcp import types


class MCPClient(Client):
    async def list_tools(self) -> types.ListToolsResult:
        result = await super().list_tools()
        return result

    async def call_tool(self, tool_name: str, tool_input: dict) -> types.CallToolResult | None:
        result = await super().call_tool(tool_name, tool_input)
        return result