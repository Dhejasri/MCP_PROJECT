
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from microsoft_teams.apps import App
import logging

logging.basicConfig(level=logging.DEBUG)

# Load environment variables
load_dotenv(Path(__file__).resolve().parent / ".env")

# Validate credentials
required_variables = [
    "CLIENT_ID",
    "CLIENT_SECRET",
    "TENANT_ID"
]

for variable in required_variables:
    if not os.getenv(variable):
        raise ValueError(f"Missing environment variable: {variable}")

print("Teams credentials loaded successfully.")

# Initialize Teams application
app = App(socket_mode=True)


@app.on_message
async def handle_message(ctx):

    await ctx.send(
        "Hello! Your MCP Support Assistant is connected."
    )


async def main():

    print("Starting Microsoft Teams bot...")
    print("Delivery method: Socket mode")

    await app.start()


if __name__ == "__main__":
    asyncio.run(main())
