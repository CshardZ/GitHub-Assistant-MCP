from dotenv import load_dotenv
import os
import json
import asyncio

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from rich.align import Align

console = Console()

from mcp_client import MCPClient
from core.llm import LLMClient
from core.prompts import SYSTEM_PROMPT

load_dotenv()

MCP_SERVER_URL = os.getenv("MCP_SERVER_URL")


async def main():
    async with MCPClient(MCP_SERVER_URL) as mcp_client:
        llm_client = LLMClient()

        # Get all available tools from mcp server
        mcp_tools = await mcp_client.list_tools()
        # Convert mcp tools to OpenAI function calling format
        llm_tools = llm_client.convert_mcp_tools(mcp_tools)

        # Conversation history list
        messages = [
            {
                'role': 'system',
                'content': SYSTEM_PROMPT
            }
        ]

        # Simple chat banner
        console.print(
            Panel(
                Align.center(
                    "[bold cyan]GitHub Assistant MCP[/bold cyan]\n"
                    "[dim]Your AI-powered GitHub companion[/dim]\n\n"
                    "[yellow]Type exit/quit/end to quit.[/yellow]"
                ),
                border_style="cyan",
                padding=(1, 2),
                expand=False
            )
        )

        # Agent tool call loop
        while True:
            user_input = Prompt.ask("\n[bold cyan]You[/bold cyan]")

            if user_input.lower() in ("exit", "quit", "end"):
                break

            # Add new message - format as per OpenAI responses api for text generation
            # reference: 
            # https://developers.openai.com/api/docs/guides/migrate-to-responses?update-generation-endpoints=responses&update-multiturn=responses#3-update-multi-turn-conversations
            message = { 'role': 'user', 'content': user_input }
            messages.append(message)

            # Send message to openai llm
            response = llm_client.send_message(messages, tools=llm_tools)
            assistant_message = response.output

            # If LLM has requested for Tool calls then execute them
            # reference: https://developers.openai.com/api/docs/guides/function-calling?api-mode=responses#handling-function-calls
            while True:
                messages.extend(assistant_message)

                requested_tools = [
                    item for item in assistant_message
                    if item.type == 'function_call'
                ]

                if not requested_tools:
                    # No more tool calls requested by model - so exit loop
                    break

                tool_outputs = []

                for tool in requested_tools:
                    result = await mcp_client.call_tool(
                        tool_name=tool.name,
                        tool_input=json.loads(tool.arguments) # JSON string to python dict
                    )
                    tool_outputs.append({
                        'type': 'function_call_output',
                        'call_id': tool.call_id,
                        'output': llm_client.convert_mcp_result(result)
                    })

                # Add all intermediate results to message history - to maintain conversation context
                # TODO: docs say: The Responses API supports the Conversations API for persistent conversations, or you can pass a previous_response_id to chain responses together.
                messages.extend(tool_outputs)
                # Send the messages history back to llm to continue or to conclude
                response = llm_client.send_message(messages, tools=llm_tools)
                assistant_message = response.output

            # print("FINAL Response Output Format: ", response)
            console.print(
                Panel(
                    Markdown(response.output_text),
                    title="[bold green]GitHub Assistant[/bold green]",
                    border_style="green",
                    padding=(1, 2)
                )
            )

        # input("\n\n\nPress enter to get full convo history")
        # print(messages)



if __name__ == "__main__":
    asyncio.run(main())