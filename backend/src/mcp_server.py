import asyncio
import json
from typing import Dict, Any, List
from mcp.server import Server
from mcp.types import TextContent
from pydantic import Field
from sqlmodel import Session
from contextlib import contextmanager
from uuid import UUID
from src.services.task_service import TaskService
from src.database.database import get_session


@contextmanager
def get_db_session():
    """Context manager for database session"""
    session = next(get_session())
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


# Create MCP server instance
server = Server("todo-task-manager")


async def add_task_impl(title: str, description: str = None, priority: str = "medium", due_date: str = None, category: str = None) -> Dict[str, Any]:
    """Implementation of the add_task functionality"""
    try:
        with get_db_session() as session:
            task_service = TaskService(session)

            # Prepare task data
            from src.models.task import TaskCreate, TaskPriority
            task_data = {
                "title": title,
                "description": description,
                "priority": TaskPriority(priority.lower()) if priority else TaskPriority.MEDIUM,
                "due_date": due_date,
                "category": category
            }

            # Remove None values
            task_data = {k: v for k, v in task_data.items() if v is not None}

            task_create = TaskCreate(**task_data)
            task = task_service.create_task(task_create)

            return {
                "success": True,
                "task_id": str(task.id),
                "message": f"Task '{task.title}' created successfully"
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error creating task: {str(e)}"
        }


async def list_tasks_impl(status: str = None, priority: str = None, search: str = None) -> Dict[str, Any]:
    """Implementation of the list_tasks functionality"""
    try:
        with get_db_session() as session:
            task_service = TaskService(session)
            tasks = task_service.get_tasks(
                status=status,
                priority=priority,
                search=search
            )

            task_list = []
            for task in tasks:
                task_list.append({
                    "id": str(task.id),
                    "title": task.title,
                    "description": task.description,
                    "status": task.status.value if hasattr(task.status, 'value') else task.status,
                    "priority": task.priority.value if hasattr(task.priority, 'value') else task.priority,
                    "due_date": task.due_date.isoformat() if task.due_date else None,
                    "category": task.category,
                    "created_at": task.created_at.isoformat() if task.created_at else None
                })

            return {
                "success": True,
                "tasks": task_list,
                "count": len(task_list)
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error listing tasks: {str(e)}"
        }


async def update_task_impl(task_id: str, title: str = None, description: str = None,
                         status: str = None, priority: str = None, due_date: str = None, category: str = None) -> Dict[str, Any]:
    """Implementation of the update_task functionality"""
    try:
        with get_db_session() as session:
            from src.models.task import TaskUpdate

            # Prepare update data
            update_data = {}
            if title is not None:
                update_data["title"] = title
            if description is not None:
                update_data["description"] = description
            if status is not None:
                update_data["status"] = status
            if priority is not None:
                update_data["priority"] = priority
            if due_date is not None:
                update_data["due_date"] = due_date
            if category is not None:
                update_data["category"] = category

            task_update = TaskUpdate(**update_data)
            task_service = TaskService(session)
            task = task_service.update_task(UUID(task_id), task_update)

            if task:
                return {
                    "success": True,
                    "message": f"Task '{task.title}' updated successfully"
                }
            else:
                return {
                    "success": False,
                    "message": "Task not found"
                }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error updating task: {str(e)}"
        }


async def delete_task_impl(task_id: str) -> Dict[str, Any]:
    """Implementation of the delete_task functionality"""
    try:
        with get_db_session() as session:
            task_service = TaskService(session)
            success = task_service.delete_task(UUID(task_id))

            if success:
                return {
                    "success": True,
                    "message": "Task deleted successfully"
                }
            else:
                return {
                    "success": False,
                    "message": "Task not found"
                }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error deleting task: {str(e)}"
        }


async def complete_task_impl(task_id: str) -> Dict[str, Any]:
    """Implementation of the complete_task functionality"""
    try:
        with get_db_session() as session:
            from src.models.task import TaskUpdate, TaskStatus
            task_service = TaskService(session)

            # Update the task status to completed
            task_update = TaskUpdate(status=TaskStatus.COMPLETED)
            task = task_service.update_task(UUID(task_id), task_update)

            if task:
                return {
                    "success": True,
                    "message": f"Task '{task.title}' marked as completed"
                }
            else:
                return {
                    "success": False,
                    "message": "Task not found"
                }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error completing task: {str(e)}"
        }


# Override the list_tools method to provide custom tools
original_list_tools = server.list_tools

async def custom_list_tools():
    """Custom implementation of list_tools to return our task management tools"""
    return {
        "tools": [
            {
                "name": "add_task",
                "description": "Add a new task. Use this when the user wants to create/add a new task.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "The title of the task"},
                        "description": {"type": "string", "description": "Detailed description of the task"},
                        "priority": {"type": "string", "description": "Priority of the task (low, medium, high, urgent)", "default": "medium"},
                        "due_date": {"type": "string", "description": "Due date in YYYY-MM-DD format"},
                        "category": {"type": "string", "description": "Category of the task"}
                    },
                    "required": ["title"]
                }
            },
            {
                "name": "list_tasks",
                "description": "List tasks with optional filters. Use this when the user wants to see tasks.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "status": {"type": "string", "description": "Filter by status (active, completed)"},
                        "priority": {"type": "string", "description": "Filter by priority (low, medium, high, urgent)"},
                        "search": {"type": "string", "description": "Search term to filter tasks by title or description"}
                    }
                }
            },
            {
                "name": "update_task",
                "description": "Update an existing task. Use this when the user wants to modify a task.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "task_id": {"type": "string", "description": "ID of the task to update"},
                        "title": {"type": "string", "description": "New title for the task"},
                        "description": {"type": "string", "description": "New description for the task"},
                        "status": {"type": "string", "description": "New status for the task (active, completed)"},
                        "priority": {"type": "string", "description": "New priority for the task (low, medium, high, urgent)"},
                        "due_date": {"type": "string", "description": "New due date in YYYY-MM-DD format"},
                        "category": {"type": "string", "description": "New category for the task"}
                    },
                    "required": ["task_id"]
                }
            },
            {
                "name": "delete_task",
                "description": "Delete a task. Use this when the user wants to remove a task.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "task_id": {"type": "string", "description": "ID of the task to delete"}
                    },
                    "required": ["task_id"]
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as completed. Use this when the user indicates a task is done.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "task_id": {"type": "string", "description": "ID of the task to mark as completed"}
                    },
                    "required": ["task_id"]
                }
            }
        ]
    }

# Replace the list_tools method
server.list_tools = custom_list_tools


# Override the call_tool method to handle our custom tools
original_call_tool = server.call_tool

async def custom_call_tool(name: str, arguments: dict) -> dict:
    """Custom implementation of call_tool to handle our task management tools"""
    try:
        if name == "add_task":
            result = await add_task_impl(
                title=arguments.get("title"),
                description=arguments.get("description"),
                priority=arguments.get("priority", "medium"),
                due_date=arguments.get("due_date"),
                category=arguments.get("category")
            )
        elif name == "list_tasks":
            result = await list_tasks_impl(
                status=arguments.get("status"),
                priority=arguments.get("priority"),
                search=arguments.get("search")
            )
        elif name == "update_task":
            result = await update_task_impl(
                task_id=arguments["task_id"],
                title=arguments.get("title"),
                description=arguments.get("description"),
                status=arguments.get("status"),
                priority=arguments.get("priority"),
                due_date=arguments.get("due_date"),
                category=arguments.get("category")
            )
        elif name == "delete_task":
            result = await delete_task_impl(
                task_id=arguments["task_id"]
            )
        elif name == "complete_task":
            result = await complete_task_impl(
                task_id=arguments["task_id"]
            )
        else:
            result = {"success": False, "message": f"Unknown tool: {name}"}

        return {
            "content": [{"type": "text", "text": json.dumps(result)}],
            "isError": not result["success"]
        }
    except Exception as e:
        error_result = {"success": False, "message": f"Tool execution error: {str(e)}"}
        return {
            "content": [{"type": "text", "text": json.dumps(error_result)}],
            "isError": True
        }

# Replace the call_tool method
server.call_tool = custom_call_tool


# Keep the original function interfaces for backward compatibility
async def add_task(title: str, description: str = None, priority: str = "medium", due_date: str = None, category: str = None) -> Dict[str, Any]:
    """Add a new task - backward compatibility function"""
    return await add_task_impl(title, description, priority, due_date, category)


async def list_tasks(status: str = None, priority: str = None, search: str = None) -> Dict[str, Any]:
    """List tasks - backward compatibility function"""
    return await list_tasks_impl(status, priority, search)


async def update_task(task_id: str, title: str = None, description: str = None,
                     status: str = None, priority: str = None, due_date: str = None, category: str = None) -> Dict[str, Any]:
    """Update a task - backward compatibility function"""
    return await update_task_impl(task_id, title, description, status, priority, due_date, category)


async def delete_task(task_id: str) -> Dict[str, Any]:
    """Delete a task - backward compatibility function"""
    return await delete_task_impl(task_id)


async def complete_task(task_id: str) -> Dict[str, Any]:
    """Complete a task - backward compatibility function"""
    return await complete_task_impl(task_id)