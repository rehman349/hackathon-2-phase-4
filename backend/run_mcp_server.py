import asyncio
import os
from mcp.server import Server
from backend.mcp_server import server

async def main():
    # Run the MCP server
    async with server.serve(
        # You can customize the port and host
        port=int(os.environ.get("MCP_PORT", 3000)),
        host=os.environ.get("MCP_HOST", "127.0.0.1"),
    ):
        print(f"MCP Server running on {os.environ.get('MCP_HOST', '127.0.0.1')}:{os.environ.get('MCP_PORT', 3000)}")
        # Keep the server running
        while True:
            await asyncio.sleep(3600)  # Sleep for an hour

if __name__ == "__main__":
    asyncio.run(main())