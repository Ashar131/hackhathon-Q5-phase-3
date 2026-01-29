# Todo AI Chatbot with MCP Integration

This project implements a Todo management system with AI chatbot capabilities using the Model Context Protocol (MCP) to enable AI assistants to interact with the task management system.

## Architecture Overview

The system consists of:
- **FastAPI Backend**: Provides REST API endpoints for the Todo application
- **MCP Server**: Implements the Model Context Protocol to expose task management tools to AI agents
- **Frontend**: React/Vercel-based user interface

## MCP Server Implementation

The MCP server is implemented in `src/mcp_server.py` and exposes the following tools:

### Available Tools

1. **add_task**
   - Description: Add a new task
   - Parameters:
     - `user_id`: The ID of the user creating the task
     - `title`: The title of the task (required)
     - `description`: Detailed description of the task (optional)
     - `priority`: Priority of the task (low, medium, high, urgent) - default: "medium"
     - `due_date`: Due date in YYYY-MM-DD format (optional)
     - `category`: Category of the task (optional)

2. **list_tasks**
   - Description: List tasks with optional filters
   - Parameters:
     - `user_id`: The ID of the user whose tasks to list
     - `status`: Filter by status (active, completed) (optional)
     - `priority`: Filter by priority (low, medium, high, urgent) (optional)
     - `search`: Search term to filter tasks by title or description (optional)

3. **update_task**
   - Description: Update an existing task
   - Parameters:
     - `user_id`: The ID of the user whose task to update
     - `task_id`: ID of the task to update (required)
     - `title`: New title for the task (optional)
     - `description`: New description for the task (optional)
     - `status`: New status for the task (active, completed) (optional)
     - `priority`: New priority for the task (low, medium, high, urgent) (optional)
     - `due_date`: New due date in YYYY-MM-DD format (optional)
     - `category`: New category for the task (optional)

4. **delete_task**
   - Description: Delete a task
   - Parameters:
     - `user_id`: The ID of the user whose task to delete
     - `task_id`: ID of the task to delete (required)

5. **complete_task**
   - Description: Mark a task as completed
   - Parameters:
     - `user_id`: The ID of the user whose task to complete
     - `task_id`: ID of the task to mark as completed (required)

## Starting the MCP Server

The MCP server can be started in two ways:

### Method 1: Standalone MCP Server
```bash
cd backend
python start_mcp_server.py
```

The server will start on port 3001 by default. You can customize the port with the `MCP_PORT` environment variable:
```bash
MCP_PORT=8080 python start_mcp_server.py
```

### Method 2: With the Full Application
The MCP server runs alongside the FastAPI application when you start the chatbot:
```bash
cd backend
python run_chatbot.py
```

In this case, both services run together:
- FastAPI app: Port 8000 (default)
- MCP server: Port 3001 (default)

## Environment Variables

- `MCP_PORT`: Port for the MCP server (default: 3001)
- `MCP_HOST`: Host for the MCP server (default: 127.0.0.1)
- `PORT`: Port for the FastAPI application (default: 8000)

## Database Integration

The MCP server uses the same database connection and models as the rest of the application:
- Connection: Managed through `src/database/database.py`
- Models: Defined in `src/models/task.py`
- Services: Implemented in `src/services/task_service.py`

## Testing

To run tests for the MCP server functionality:
```bash
cd backend
python test_mcp_server.py
```

## Manifest File

The `mcp_manifest.json` file describes the capabilities of the MCP server for discovery by AI clients.