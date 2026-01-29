'use client';

import { useState, useRef, useEffect } from 'react';
import { useToast } from '@/src/context/toast';

interface Message {
  id?: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp?: Date;
}

interface ToolCall {
  name: string;
  arguments: Record<string, any>;
  result: Record<string, any>;
}

interface ChatResponse {
  conversation_id: string;
  response: string;
  tool_calls: ToolCall[];
}

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<string | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const { addToast: showToast } = useToast();

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!inputValue.trim() || isLoading) return;

    // Set loading state immediately to prevent duplicate submissions
    setIsLoading(true);

    // Add user message
    const userMessage: Message = {
      role: 'user',
      content: inputValue,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');

    try {
      // Prepare request
      const requestBody: {
        message: string;
        conversation_id?: string;
      } = {
        message: inputValue
      };

      if (conversationId) {
        requestBody.conversation_id = conversationId;
      }

      // Make API call to backend
      console.log('Making chat API call with request:', requestBody);

      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestBody)
      });

      console.log('Chat API response status:', response.status);

      if (!response.ok) {
        const errorText = await response.text();
        console.error('Chat API error response:', errorText);
        throw new Error(errorText || `HTTP error! status: ${response.status}`);
      }

      const data: ChatResponse = await response.json();
      console.log('Chat API response data:', data);

      // Update conversation ID
      if (data.conversation_id && !conversationId) {
        setConversationId(data.conversation_id);
      }

      // Add assistant message
      const assistantMessage: Message = {
        role: 'assistant',
        content: data.response,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, assistantMessage]);

      // Show tool call information if any
      if (data.tool_calls && data.tool_calls.length > 0) {
        console.log('Tool calls executed:', data.tool_calls);
        // Optionally show tool call notifications
      }
    } catch (error: any) {
      console.error('Chat error:', error);
      showToast(`Error: ${error.message}`, 'error');

      // Add error message to chat
      const errorMessage: Message = {
        role: 'assistant',
        content: `Sorry, I encountered an error: ${error.message}`,
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="bg-white rounded-lg shadow-md overflow-hidden">
          {/* Chat Header */}
          <div className="bg-blue-600 text-white p-4">
            <h1 className="text-xl font-bold">AI Todo Assistant</h1>
            <p className="text-sm opacity-80">
              {conversationId ? `Conversation: ${conversationId.substring(0, 8)}...` : 'Start a new conversation'}
            </p>
          </div>

          {/* Messages Container */}
          <div className="h-96 overflow-y-auto p-4 bg-gray-50">
            {messages.length === 0 ? (
              <div className="flex flex-col items-center justify-center h-full text-gray-500">
                <p className="text-lg mb-2">Welcome to the AI Todo Assistant!</p>
                <p className="text-sm">Ask me to add, list, update, delete, or complete tasks.</p>
                <div className="mt-4 grid grid-cols-1 gap-2 text-xs text-left w-full max-w-md">
                  <div className="bg-blue-100 p-2 rounded"><strong>Add:</strong> "Add a task to buy groceries"</div>
                  <div className="bg-green-100 p-2 rounded"><strong>List:</strong> "Show my tasks"</div>
                  <div className="bg-yellow-100 p-2 rounded"><strong>Update:</strong> "Change task description"</div>
                  <div className="bg-red-100 p-2 rounded"><strong>Delete:</strong> "Remove the meeting task"</div>
                  <div className="bg-purple-100 p-2 rounded"><strong>Complete:</strong> "Mark shopping as done"</div>
                </div>
              </div>
            ) : (
              <div className="space-y-4">
                {messages.map((message, index) => (
                  <div
                    key={index}
                    className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                  >
                    <div
                      className={`max-w-[80%] rounded-lg p-3 ${
                        message.role === 'user'
                          ? 'bg-blue-500 text-white'
                          : 'bg-gray-200 text-gray-800'
                      }`}
                    >
                      <div className="whitespace-pre-wrap">{message.content}</div>
                      {message.timestamp && (
                        <div className={`text-xs mt-1 ${message.role === 'user' ? 'text-blue-200' : 'text-gray-500'}`}>
                          {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                        </div>
                      )}
                    </div>
                  </div>
                ))}
                {isLoading && (
                  <div className="flex justify-start">
                    <div className="bg-gray-200 text-gray-800 rounded-lg p-3">
                      <div className="flex space-x-2">
                        <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"></div>
                        <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce delay-75"></div>
                        <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce delay-150"></div>
                      </div>
                    </div>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>
            )}
          </div>

          {/* Input Area */}
          <form onSubmit={handleSubmit} className="border-t p-4 bg-white">
            <div className="flex">
              <input
                type="text"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                placeholder="Type your message here (e.g., 'Add a task to call mom')"
                className="flex-1 border border-gray-300 rounded-l-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                disabled={isLoading}
              />
              <button
                type="submit"
                disabled={isLoading || !inputValue.trim()}
                className="bg-blue-600 text-white px-6 py-2 rounded-r-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Send
              </button>
            </div>
            <div className="mt-2 text-xs text-gray-500">
              Examples: "Add task: Buy milk", "Show my urgent tasks", "Complete task 1", "Delete task about meeting"
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}