from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import Dict, Any, Optional
from uuid import UUID
import json
import os
from datetime import datetime
from src.database.database import get_session
from src.models.conversation import Conversation, Message, MessageCreate, ConversationCreate
from src.services.task_service import TaskService
import cohere
from src.mcp_server import add_task, list_tasks, update_task, delete_task, complete_task

router = APIRouter()


from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None

@router.post("/chat")
async def chat(
    request: ChatRequest,
    session: Session = Depends(get_session)
):
    """
    Chat endpoint that processes user input and returns AI response
    """
    try:
        message = request.message
        conversation_id = request.conversation_id

        # Create or get conversation (without user association)
        if conversation_id:
            try:
                conv_uuid = UUID(conversation_id)
                conversation = session.get(Conversation, conv_uuid)
                if not conversation:
                    raise HTTPException(status_code=404, detail="Conversation not found")
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid conversation ID")
        else:
            # Create new conversation (without user association)
            conversation_data = ConversationCreate()
            conversation = Conversation.model_validate(conversation_data)
            session.add(conversation)
            session.commit()
            session.refresh(conversation)

        # Store user message in DB
        message_data = MessageCreate(
            conversation_id=conversation.id,
            role="user",
            content=message
        )
        user_message = Message.model_validate(message_data)
        session.add(user_message)
        session.commit()

        # Get conversation history
        conversation_history = session.exec(
            select(Message)
            .where(Message.conversation_id == conversation.id)
            .order_by(Message.created_at)
        ).all()

        # Format history for the AI
        formatted_history = []
        for msg in conversation_history:
            formatted_history.append({
                "role": msg.role,
                "content": msg.content
            })

        # Use Cohere API key for OpenAI Agents SDK compatibility
        cohere_api_key = os.getenv("COHERE_API_KEY")
        print(f"DEBUG: COHERE_API_KEY value: {'SET' if cohere_api_key else 'NOT SET'}")
        if not cohere_api_key:
            # Fallback response if API key is not set
            print("WARNING: COHERE_API_KEY not set, returning fallback response")
            print(f"Available environment variables containing 'KEY': {[k for k in os.environ.keys() if 'KEY' in k.upper()]}")
            print(f"Available environment variables containing 'API': {[k for k in os.environ.keys() if 'API' in k.upper()]}")
            ai_response = "I'm an AI assistant, but the API key is not configured. Please contact the administrator."

            # Store AI response in DB
            ai_message_data = MessageCreate(
                conversation_id=conversation.id,
                role="assistant",
                content=ai_response
            )
            ai_message = Message.model_validate(ai_message_data)
            session.add(ai_message)
            session.commit()

            return {
                "conversation_id": str(conversation.id),
                "response": ai_response,
                "tool_calls": []
            }

        # Initialize Cohere client
        co = cohere.Client(cohere_api_key)

        # Define tools for the agent (these map to our MCP tools)
        tools = [
            {
                "name": "add_task",
                "description": "Add a new task. Use this when the user wants to create/add a new task.",
                "parameter_definitions": {
                    "title": {"type": "str", "required": True, "description": "The title of the task"},
                    "description": {"type": "str", "required": False, "description": "Detailed description of the task"},
                    "priority": {"type": "str", "required": False, "description": "Priority of the task (low, medium, high, urgent)", "default": "medium"},
                    "due_date": {"type": "str", "required": False, "description": "Due date in YYYY-MM-DD format"},
                    "category": {"type": "str", "required": False, "description": "Category of the task"}
                }
            },
            {
                "name": "list_tasks",
                "description": "List tasks with optional filters. Use this when the user wants to see their tasks.",
                "parameter_definitions": {
                    "status": {"type": "str", "required": False, "description": "Filter by status (active, completed)"},
                    "priority": {"type": "str", "required": False, "description": "Filter by priority (low, medium, high, urgent)"},
                    "search": {"type": "str", "required": False, "description": "Search term to filter tasks by title or description"}
                }
            },
            {
                "name": "update_task",
                "description": "Update an existing task. Use this when the user wants to modify a task.",
                "parameter_definitions": {
                    "task_id": {"type": "str", "required": True, "description": "ID of the task to update"},
                    "title": {"type": "str", "required": False, "description": "New title for the task"},
                    "description": {"type": "str", "required": False, "description": "New description for the task"},
                    "status": {"type": "str", "required": False, "description": "New status for the task (active, completed)"},
                    "priority": {"type": "str", "required": False, "description": "New priority for the task (low, medium, high, urgent)"},
                    "due_date": {"type": "str", "required": False, "description": "New due date in YYYY-MM-DD format"},
                    "category": {"type": "str", "required": False, "description": "New category for the task"}
                }
            },
            {
                "name": "delete_task",
                "description": "Delete a task. Use this when the user wants to remove a task.",
                "parameter_definitions": {
                    "task_id": {"type": "str", "required": True, "description": "ID of the task to delete"}
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as completed. Use this when the user indicates a task is done.",
                "parameter_definitions": {
                    "task_id": {"type": "str", "required": True, "description": "ID of the task to mark as completed"}
                }
            }
        ]

        # For Cohere, we need to first get the model's response to see if it wants to use tools
        # Cohere's approach to tool use is different - it generates a text response that may indicate tool usage
        # We'll use a simpler approach where we detect intent in the response and execute tools accordingly

        # First, try to detect if the user wants to perform a specific action
        import re

        # Simple intent detection based on the user message
        message_lower = message.lower()

        # For now, let's call the Cohere API with the message
        try:
            response = co.chat(
                message=message,
                chat_history=formatted_history[:-1],  # Exclude the current message
                model="command-r-plus"
            )
            ai_response = response.text
        except Exception as e:
            print(f"Cohere API error: {str(e)}")
            ai_response = f"I encountered an error processing your request: {str(e)}. Please try again."

        # Process the response to determine if any tools should be called
        tool_calls = []

        # Simple keyword-based tool detection - this is a simplified approach
        # In a real implementation, you would use a more sophisticated intent detection
        detected_tool_call = None
        tool_arguments = {}

        # Detect intent from the original user message
        if any(word in message_lower for word in ["add", "create", "make", "new"]):
            # Try to extract task details from the message
            import re
            title_match = re.search(r'(?:to|that|for)\s+(.+?)(?:\s|$|[,.])', message_lower)
            if title_match:
                title = title_match.group(1).strip()
                if title:
                    detected_tool_call = "add_task"
                    tool_arguments = {"title": title}

        elif any(word in message_lower for word in ["list", "show", "display", "all", "my"]):
            detected_tool_call = "list_tasks"

        elif any(word in message_lower for word in ["complete", "done", "finish", "mark"]):
            # Try to find task ID or title
            id_match = re.search(r'task\s+(\d+)', message)
            if id_match:
                detected_tool_call = "complete_task"
                tool_arguments = {"task_id": id_match.group(1)}

        elif any(word in message_lower for word in ["delete", "remove", "cancel"]):
            # Try to find task ID or title
            id_match = re.search(r'task\s+(\d+)', message)
            if id_match:
                detected_tool_call = "delete_task"
                tool_arguments = {"task_id": id_match.group(1)}

        elif any(word in message_lower for word in ["update", "change", "modify", "edit"]):
            # Try to find task ID or title
            id_match = re.search(r'task\s+(\d+)', message)
            if id_match:
                detected_tool_call = "update_task"
                tool_arguments = {"task_id": id_match.group(1)}

        # Execute detected tool if found
        if detected_tool_call:
            # Execute the tool call
            tool_result = await execute_tool_call_simple(detected_tool_call, tool_arguments, session)
            tool_calls.append({
                "name": detected_tool_call,
                "arguments": tool_arguments,
                "result": tool_result
            })

            # Update the AI response based on tool results
            if tool_result.get("success"):
                ai_response = f"{tool_result.get('message', '')}\n\n{ai_response}"
            else:
                ai_response = f"Error: {tool_result.get('message', 'An error occurred')}\n\n{ai_response}"

        # Store AI response in DB
        ai_message_data = MessageCreate(
            user_id=user_id,
            conversation_id=conversation.id,
            role="assistant",
            content=ai_response
        )
        ai_message = Message.model_validate(ai_message_data)
        session.add(ai_message)
        session.commit()

        return {
            "conversation_id": str(conversation.id),
            "response": ai_response,
            "tool_calls": tool_calls
        }

    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        print(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Chat processing error: {str(e)}")


async def execute_tool_call_simple(tool_name: str, arguments: dict, session: Session):
    """Execute a tool call and return the result"""
    # Remove user_id from arguments since we're not using authentication
    if 'user_id' in arguments:
        del arguments['user_id']

    try:
        if tool_name == "add_task":
            return await add_task(**arguments)
        elif tool_name == "list_tasks":
            return await list_tasks(**arguments)
        elif tool_name == "update_task":
            return await update_task(**arguments)
        elif tool_name == "delete_task":
            return await delete_task(**arguments)
        elif tool_name == "complete_task":
            return await complete_task(**arguments)
        else:
            return {"success": False, "message": f"Unknown tool: {tool_name}"}
    except Exception as e:
        return {"success": False, "message": f"Tool execution error: {str(e)}"}


async def execute_tool_call(tool_call, session: Session):
    """Execute a tool call and return the result"""
    tool_name = tool_call.name
    arguments = tool_call.parameters

    # Remove user_id from arguments since we're not using authentication
    if 'user_id' in arguments:
        del arguments['user_id']

    try:
        if tool_name == "add_task":
            return await add_task(**arguments)
        elif tool_name == "list_tasks":
            return await list_tasks(**arguments)
        elif tool_name == "update_task":
            return await update_task(**arguments)
        elif tool_name == "delete_task":
            return await delete_task(**arguments)
        elif tool_name == "complete_task":
            return await complete_task(**arguments)
        else:
            return {"success": False, "message": f"Unknown tool: {tool_name}"}
    except Exception as e:
        return {"success": False, "message": f"Tool execution error: {str(e)}"}