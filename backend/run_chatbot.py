import asyncio
import subprocess
import sys
import threading
from src.mcp_server import server
import uvicorn
import os


def run_mcp_server():
    """Run the MCP server in a separate thread"""
    async def start_server():
        # Get MCP server port from environment or use default
        mcp_port = int(os.getenv("MCP_PORT", "3001"))

        async with server:
            await server.run_tcp(mcp_port)

    # Run the async server
    asyncio.run(start_server())


def run_fastapi_app():
    """Run the FastAPI application"""
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000")),
        reload=True
    )


if __name__ == "__main__":
    print("Starting Todo AI Chatbot...")
    print("MCP Server will run on port:", os.getenv("MCP_PORT", "3001"))
    print("FastAPI App will run on port:", os.getenv("PORT", "8000"))

    # Start MCP server in a separate thread
    mcp_thread = threading.Thread(target=run_mcp_server, daemon=True)
    mcp_thread.start()

    # Run FastAPI app in main thread
    run_fastapi_app()