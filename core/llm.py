from dotenv import load_dotenv
import os
from openai import OpenAI
from mcp import types

load_dotenv()


class LLMClient:
    def __init__(self, model=None):
        self.model = model or "gpt-4o-mini"
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def send_message(self, messages, tools=[]):
        """
        Give LLM the conversation and thinking history with tools to generate next resposne
        """
        # Using OpenAI responses API here
        return self.client.responses.create(
            model=self.model,
            input=messages,
            tools=tools
        )

    @staticmethod
    def convert_mcp_tools(tools: types.ListToolsResult):
        """
        Convert MCP standard tool definition to OpenAI function calling format
        reference: https://developers.openai.com/api/docs/guides/function-calling?utm_source=chatgpt.com&api-mode=responses#defining-functions
        """
        converted_tools = []
        for tool in tools.tools:
            converted_tool = {
                "type": "function",
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.input_schema,
                "strict": False
            }
            converted_tools.append(converted_tool)

        return converted_tools

    @staticmethod
    def convert_mcp_result(result: types.CallToolResult):
        """
        Extract MCP tool result content into string.
        """
        return "\n".join(
            item.text
            for item in result.content
            if isinstance(item, types.TextContent)
        )