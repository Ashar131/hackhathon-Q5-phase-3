# Todo AI Chatbot Specification (Phase III)

## 1. Overview
Create an AI-powered chatbot that can manage todo tasks through natural language. The chatbot must support core task operations using natural language processing and MCP tools.

### 1.1 Objectives
- Enable natural language task management (add, list, update, delete, complete)
- Integrate with existing task management system via MCP tools
- Maintain conversation history in database
- Ensure stateless backend operation
- Preserve existing application architecture

### 1.2 Success Criteria
- Users can manage tasks via natural language commands
- All existing functionality remains intact
- Proper authentication and user isolation maintained
- Conversation history persisted in database
- MCP tools properly integrated with AI agent

## 2. Technical Architecture

### 2.1 Technology Stack
- **Frontend**: Next.js 16+ (App Router) with OpenAI ChatKit
- **Backend**: FastAPI with Python 3.9+
- **Database**: Neon Serverless PostgreSQL with SQLModel
- **Authentication**: Better Auth with JWT
- **AI Framework**: OpenAI Agents SDK with Cohere compatibility
- **MCP Protocol**: Official MCP SDK for tool integration
- **AI Model**: Cohere Command-R Plus

### 2.2 System Boundaries
- The AI chatbot integrates into the existing todo application
- MCP tools provide task operations to the AI agent
- JWT authentication secures all endpoints
- Conversation history stored in PostgreSQL database
- Frontend ChatKit UI connects to backend API

## 3. Database Schema

### 3.1 Conversation Table
```sql
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### 3.2 Message Table
```sql
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    conversation_id UUID NOT NULL REFERENCES conversations(id),
    role VARCHAR(20) NOT NULL CHECK (role IN ('user', 'assistant')),
    content TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### 3.3 Relationship Constraints
- Messages belong to conversations (one-to-many)
- Both tables reference user_id for data isolation
- Foreign key constraint ensures referential integrity

## 4. MCP Tools Specification

### 4.1 add_task Tool
**Purpose**: Create a new task via natural language command
**Parameters**:
- `user_id` (string, required): User identifier from JWT
- `title` (string, required): Task title
- `description` (string, optional): Task description
- `priority` (string, optional, default: "medium"): Task priority (low, medium, high, urgent)
- `due_date` (string, optional): Due date in ISO format
- `category` (string, optional): Task category

**Return Value**:
- `success` (boolean): Operation success status
- `task_id` (string): Created task ID
- `message` (string): Success/error message

**Security**: Validates user_id matches JWT token

### 4.2 list_tasks Tool
**Purpose**: Retrieve user's tasks with optional filtering
**Parameters**:
- `user_id` (string, required): User identifier from JWT
- `status` (string, optional): Filter by status (active, completed)
- `priority` (string, optional): Filter by priority (low, medium, high, urgent)
- `search` (string, optional): Search term for title/description

**Return Value**:
- `success` (boolean): Operation success status
- `tasks` (array): Array of task objects with id, title, description, status, priority, due_date, category, created_at
- `count` (number): Number of tasks returned

**Security**: Validates user_id matches JWT token

### 4.3 complete_task Tool
**Purpose**: Mark a task as completed
**Parameters**:
- `user_id` (string, required): User identifier from JWT
- `task_id` (string, required): Task to complete

**Return Value**:
- `success` (boolean): Operation success status
- `message` (string): Success/error message

**Security**: Validates user owns the task via JWT token

### 4.4 delete_task Tool
**Purpose**: Remove a task from user's list
**Parameters**:
- `user_id` (string, required): User identifier from JWT
- `task_id` (string, required): Task to delete

**Return Value**:
- `success` (boolean): Operation success status
- `message` (string): Success/error message

**Security**: Validates user owns the task via JWT token

### 4.5 update_task Tool
**Purpose**: Modify an existing task
**Parameters**:
- `user_id` (string, required): User identifier from JWT
- `task_id` (string, required): Task to update
- `title` (string, optional): New title
- `description` (string, optional): New description
- `status` (string, optional): New status (active, completed)
- `priority` (string, optional): New priority (low, medium, high, urgent)
- `due_date` (string, optional): New due date in ISO format
- `category` (string, optional): New category

**Return Value**:
- `success` (boolean): Operation success status
- `message` (string): Success/error message

**Security**: Validates user owns the task via JWT token

## 5. API Endpoints

### 5.1 POST /api/chat
**Purpose**: Process natural language input and return AI-generated response
**Authentication**: JWT Bearer token required in Authorization header

**Request Body**:
```typescript
{
  message: string,           // User's natural language input
  conversation_id?: string   // Optional existing conversation ID
}
```

**Response**:
```typescript
{
  conversation_id: string,   // ID of the conversation
  response: string,          // AI-generated response
  tool_calls: Array<{        // Array of tools executed
    name: string,
    arguments: object,
    result: object
  }>
}
```

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>` (required)

**Flow**:
1. Validate JWT token and extract user_id
2. Create/load conversation from database
3. Store user message in conversation history
4. Format conversation history for AI processing
5. Initialize Cohere client with OpenAI Agents SDK compatibility
6. Execute AI chat with MCP tools available
7. Process any tool calls executed by AI
8. Store assistant response in conversation history
9. Return response and tool call information

**Error Handling**:
- 401: Invalid or missing JWT token
- 404: Conversation not found
- 500: Internal server error

## 6. AI Integration with Cohere

### 6.1 Cohere Client Setup
```python
import cohere
from openai import OpenAI

# Initialize Cohere client for OpenAI Agents SDK compatibility
co = cohere.Client(api_key=os.getenv("COHERE_API_KEY"))

# Alternative OpenAI compatibility setup
client = OpenAI(
    api_key=os.getenv("COHERE_API_KEY"),
    base_url="https://api.cohere.com/v1/compatibility/v1"
)
```

### 6.2 AI Agent Configuration
- **Model**: command-r-plus
- **Temperature**: 0.7 (balanced creativity/reliability)
- **Max Tokens**: 500 (sufficient for task operations)
- **Tools**: MCP tools defined above
- **System Prompt**: Natural language task management with tool usage

### 6.3 Tool Definitions for AI
The AI agent receives these tools definitions to understand available operations:
```json
[
  {
    "name": "add_task",
    "description": "Add a new task. Use this when the user wants to create/add a new task.",
    "parameter_definitions": { ... }
  },
  {
    "name": "list_tasks",
    "description": "List tasks with optional filters. Use this when the user wants to see their tasks.",
    "parameter_definitions": { ... }
  },
  {
    "name": "update_task",
    "description": "Update an existing task. Use this when the user wants to modify a task.",
    "parameter_definitions": { ... }
  },
  {
    "name": "delete_task",
    "description": "Delete a task. Use this when the user wants to remove a task.",
    "parameter_definitions": { ... }
  },
  {
    "name": "complete_task",
    "description": "Mark a task as completed. Use this when the user indicates a task is done.",
    "parameter_definitions": { ... }
  }
]
```

## 7. Frontend Implementation

### 7.1 Chat UI Component
- **Location**: `/frontend/app/chat/page.tsx`
- **Framework**: React with Next.js App Router
- **UI Library**: Tailwind CSS with existing application styling
- **Chat Interface**: OpenAI ChatKit-style implementation

### 7.2 Chat Features
- Real-time message display with user/assistant differentiation
- Loading indicators during AI processing
- Conversation persistence using conversation_id
- JWT token handling for authentication
- Error handling and toast notifications
- Example prompts for user guidance

### 7.3 Chat Navigation
- Add "AI Chat" link to existing navigation
- Floating chat button accessible from all pages (optional enhancement)
- Maintain consistent application branding

### 7.4 Authentication Integration
- Retrieve JWT token from localStorage/sessionStorage
- Include token in Authorization header for API requests
- Handle authentication failures gracefully
- Redirect to login if token is missing/expired

## 8. Security Requirements

### 8.1 JWT Authentication
- All `/api/chat` requests require valid JWT token
- Token validated against BETTER_AUTH_SECRET
- Extract user_id from token payload
- Enforce user isolation for all operations

### 8.2 Data Isolation
- Users can only access their own conversations
- Users can only modify their own tasks
- MCP tools validate user ownership before operations
- Database queries filter by user_id

### 8.3 Input Validation
- Sanitize user input before storing in database
- Validate conversation_id format
- Prevent injection attacks in AI processing
- Validate tool parameters before execution

## 9. Environment Variables

### 9.1 Backend (.env)
```bash
# Database
DATABASE_URL=postgresql://username:password@host:port/database

# Authentication
BETTER_AUTH_SECRET=your_better_auth_secret

# AI Integration
COHERE_API_KEY=your_cohere_api_key

# Application
APP_ENV=development
```

### 9.2 Frontend (.env.local)
```bash
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
NEXT_PUBLIC_OPENAI_DOMAIN_KEY=your_openai_domain_key  # Optional
```

## 10. Deployment Requirements

### 10.1 Backend Services
- FastAPI application serving chat endpoint
- MCP server for tool operations
- PostgreSQL database with Neon Serverless
- Environment variables securely configured

### 10.2 Frontend Services
- Next.js application with static hosting
- Environment variables configured for API access
- SSL certificate for production

### 10.3 Monitoring
- Log conversation start/end for debugging
- Monitor tool execution success/failure rates
- Track API response times
- Error logging for failed authentication attempts

## 11. Testing Requirements

### 11.1 Unit Tests
- MCP tool functions with mocked database
- JWT validation middleware
- Database model operations
- Tool parameter validation

### 11.2 Integration Tests
- Full chat endpoint with JWT authentication
- Conversation creation/loading
- Tool execution with real database
- Error handling scenarios

### 11.3 End-to-End Tests
- Complete chat session from frontend
- JWT token handling
- Conversation persistence
- Tool call execution and response

## 12. Performance Requirements

### 12.1 Response Times
- Chat endpoint response: < 3 seconds
- Tool execution: < 1 second each
- Database queries: < 200ms

### 12.2 Scalability
- Support multiple concurrent conversations
- Efficient database indexing for conversation queries
- Connection pooling for database operations

## 13. Error Handling

### 13.1 Client Errors (4xx)
- Invalid JWT token (401)
- Missing conversation (404)
- Invalid request format (400)

### 13.2 Server Errors (5xx)
- Database connection failures (500)
- AI service unavailability (500)
- MCP server errors (500)

### 13.3 Graceful Degradation
- Inform users of AI service issues
- Preserve conversation state during errors
- Provide helpful error messages