'use client';

import { useState, useEffect } from 'react';
import { getTasks } from '@/lib/api';
import { TaskList } from '@/components/ui/TaskList';
import { Task } from '@/lib/api';

export default function TasksPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        const tasksData = await getTasks();
        if (tasksData) {
          setTasks(tasksData.tasks);
        }
      } catch (error) {
        console.error('Error fetching tasks:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, []);

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="bg-white shadow overflow-hidden sm:rounded-lg">
            <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
              <h3 className="text-lg leading-6 font-medium text-gray-900">Your Tasks</h3>
              <p className="mt-1 text-sm text-gray-500">Manage your tasks here</p>
            </div>
            <div className="px-4 py-5 sm:p-6">
              <p className="text-gray-500">Loading tasks...</p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <div className="bg-white shadow overflow-hidden sm:rounded-lg">
          <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
            <h3 className="text-lg leading-6 font-medium text-gray-900">Your Tasks</h3>
            <p className="mt-1 text-sm text-gray-500">Manage your tasks here</p>
          </div>
          <div className="px-4 py-5 sm:p-6">
            {tasks.length > 0 ? (
              <TaskList tasks={tasks} />
            ) : (
              <p className="text-gray-500">No tasks yet. Create your first task!</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}