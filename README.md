# Todo App - Full Stack Application with AI Chatbot

A modern full-stack todo application built with Next.js, TypeScript, and FastAPI, featuring an AI-powered chatbot for natural language task management.

## Tech Stack

- **Frontend**: Next.js 15 (App Router), TypeScript, Tailwind CSS
- **UI Components**: Headless UI, Heroicons
- **Styling**: Tailwind CSS with shadcn/ui-inspired components
- **Backend**: FastAPI with Python
- **ORM**: SQLModel
- **Database**: PostgreSQL (Neon Serverless)
- **Authentication**: Better Auth (JWT)
- **AI Framework**: OpenAI Agents SDK via Cohere API
- **MCP Server**: Official MCP SDK for tool integration
- **AI Models**: Cohere Command-R Plus
- **Deployment**: Vercel (Frontend), Railway/Deta/etc. (Backend)

## Features

- User authentication and authorization
- Task management (Create, Read, Update, Delete)
- Task filtering and searching
- Dashboard with statistics
- Natural language AI chatbot for task management
- MCP tools for add, list, update, delete, and complete tasks
- Conversation history persistence in database
- Responsive design for all devices
- Modern UI with Tailwind CSS

## Environment Variables

### Frontend (.env.local)

```bash
NEXT_PUBLIC_API_BASE_URL=https://your-backend-url.com/api
```

### Backend (.env)

```bash
# Database Configuration
DATABASE_URL='postgresql://username:password@host:port/database'

# Authentication
BETTER_AUTH_SECRET=your_better_auth_secret

# AI and Chatbot
COHERE_API_KEY=your_cohere_api_key

# Application
APP_ENV=production
APP_DEBUG=false
APP_TIMEZONE=UTC

# Better Auth Configuration
BETTER_AUTH_SECRET=your_better_auth_secret
BETTER_AUTH_URL=https://your-frontend-url.com

# Frontend URL
FRONTEND_URL=https://your-frontend-url.com
```

### Frontend (.env.local)

```bash
NEXT_PUBLIC_API_BASE_URL=https://your-backend-url.com/api
NEXT_PUBLIC_OPENAI_DOMAIN_KEY=your_openai_domain_key  # Optional, for enhanced features
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Ashar131/Hackhathon-2-phase-2.git
cd Hackhathon-2-phase-2
```

2. Navigate to the frontend directory:
```bash
cd frontend
```

3. Install dependencies:
```bash
npm install
```

4. Set up environment variables (copy `.env.example` to `.env.local` and update values)

5. Run the development server:
```bash
npm run dev
```

6. For the backend, navigate to the backend directory:
```bash
cd ../backend
```

7. Install backend dependencies:
```bash
pip install -r requirements.txt
```

8. Set up backend environment variables (copy `.env.example` to `.env` and update values)

9. Run the backend with AI chatbot support:
```bash
python run_chatbot.py
```

## Available Scripts

In the frontend directory, you can run:

- `npm run dev` - Starts the development server
- `npm run build` - Builds the production-ready application
- `npm run start` - Starts the production server
- `npm run lint` - Runs ESLint to check for code issues

In the backend directory, you can run:

- `python run_chatbot.py` - Starts the backend with AI chatbot support (runs both FastAPI and MCP server)

## Model Context Protocol (MCP) Server

The application features an integrated Model Context Protocol (MCP) server that enables AI assistants to perform task management operations. The MCP server runs on port 3001 and provides the following tools:

- `add_task`: Create new tasks with title, description, priority, due date, and category
- `list_tasks`: Retrieve and filter tasks with optional status, priority, and search filters
- `update_task`: Modify existing tasks with any of their attributes
- `delete_task`: Remove tasks from the system
- `complete_task`: Mark tasks as completed

## AI Chatbot Capabilities

The AI chatbot understands natural language commands for task management and leverages the MCP tools:

- **Add tasks**: "Add a task to buy groceries", "Create a task to call John tomorrow"
- **List tasks**: "Show my tasks", "What are my urgent tasks?", "List completed tasks"
- **Update tasks**: "Change the description of my meeting task", "Update the due date for project"
- **Complete tasks**: "Mark shopping as done", "Complete the report task"
- **Delete tasks**: "Delete the old task", "Remove the meeting reminder"

The chatbot uses MCP tools to interact with the task management system and maintains conversation history in the database.

## API Endpoints

- `/api/chat` - POST endpoint for AI chatbot interactions
- `/api/tasks/*` - Existing task management endpoints (unchanged)
- `/api/dashboard/*` - Existing dashboard endpoints (unchanged)

## Deployment

### Frontend Deployment (Vercel)

1. Connect your GitHub repository to Vercel
2. Add the required environment variables in Vercel dashboard
3. Deploy!

### Backend Deployment

Deploy your FastAPI backend to platforms like Railway, Deta, or AWS.

## API Endpoints

The application communicates with the backend API for all data operations. The API base URL is configured via the `NEXT_PUBLIC_API_BASE_URL` environment variable.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.