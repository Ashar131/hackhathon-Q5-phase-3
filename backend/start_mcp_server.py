#!/usr/bin/env python3
"""
MCP Server for Todo Application

This script starts the Model Context Protocol server that provides
task management capabilities to AI assistants.
"""

import asyncio
import os
import signal
import sys
from contextlib import asynccontextmanager

from src.mcp_server import server


@asynccontextmanager
async def lifespan():
    """Lifespan context manager for the MCP server"""
    print("Starting Todo Task Manager MCP Server...")

    # Set up signal handlers for graceful shutdown
    def signal_handler(signum, frame):
        print(f"\nReceived signal {signum}, shutting down gracefully...")
        raise KeyboardInterrupt

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    try:
        yield
    finally:
        print("Shutting down Todo Task Manager MCP Server...")


async def main():
    """Main entry point for the MCP server"""
    port = int(os.getenv("MCP_PORT", "3001"))
    host = os.getenv("MCP_HOST", "127.0.0.1")

    print(f"MCP Server starting on {host}:{port}")
    print("Available tools:")
    print("  - add_task: Add a new task")
    print("  - list_tasks: List tasks with optional filters")
    print("  - update_task: Update an existing task")
    print("  - delete_task: Delete a task")
    print("  - complete_task: Mark a task as completed")
    print("\nPress Ctrl+C to stop the server")

    try:
        async with lifespan():
            await server.run_tcp(host, port)
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Server error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())