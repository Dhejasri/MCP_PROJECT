
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # Configure MCP server
    server_path = Path(__file__).resolve().parent / "gmail_server.py"

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)]
    )

    # Establish connection
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize MCP session
            await session.initialize()

            # Discover available tools
            tools = await session.list_tools()

            print("Available tools:")

            for tool in tools.tools:
                print("Name:", tool.name)
                print("Description:", tool.description)
                print("Schema:", tool.inputSchema)
                print("-" * 50)

            # Execute a tool
            result = await session.call_tool(
                "list_unread_emails",
                arguments={"limit": 2}
            )

            print("Is Error:", result.isError)

            for content in result.content:
                if content.type == "text":
                    print("Result:", content.text)


if __name__ == "__main__":
    asyncio.run(main())
