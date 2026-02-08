'use client';

import { useState, useEffect } from 'react';
import { useAuth } from '@/components/auth/AuthProvider';
import ChatInterface from '@/components/ui/ChatInterface';
import { getTasks } from '@/lib/api';
import { TaskList } from '@/components/ui/TaskList';
import { Task } from '@/lib/api';

export default function ChatPage() {
  const { user } = useAuth();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        if (user) {
          const tasksData = await getTasks();
          if (tasksData) {
            setTasks(tasksData.tasks);
          }
        }
      } catch (error) {
        console.error('Error fetching tasks:', error);
      } finally {
        setLoading(false);
      }
    };

    if (user) {
      fetchTasks();
    }
  }, [user]);

  if (!user) {
    return (
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="bg-white shadow overflow-hidden sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
              <h3 className="text-lg leading-6 font-medium text-gray-900">AI Chat Interface</h3>
              <p className="mt-1 text-sm text-gray-500">Please sign in to use the AI assistant</p>
            </div>
            <div className="px-4 py-5 sm:p-6">
              <p className="text-gray-500">You need to be signed in to access the AI chat interface.</p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Chat Interface */}
          <div className="lg:col-span-1">
            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
              <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
                <h3 className="text-lg leading-6 font-medium text-gray-900">AI Task Assistant</h3>
                <p className="mt-1 text-sm text-gray-500">Chat with the AI to manage your tasks</p>
              </div>
              <div className="p-4">
                <ChatInterface />
              </div>
            </div>
          </div>

          {/* Tasks List */}
          <div className="lg:col-span-1">
            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
              <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
                <h3 className="text-lg leading-6 font-medium text-gray-900">Your Tasks</h3>
                <p className="mt-1 text-sm text-gray-500">Current task list</p>
              </div>
              <div className="px-4 py-5 sm:p-6">
                {loading ? (
                  <p className="text-gray-500">Loading tasks...</p>
                ) : tasks.length > 0 ? (
                  <TaskList tasks={tasks} />
                ) : (
                  <p className="text-gray-500">No tasks yet. Add tasks using the AI assistant!</p>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}