'use client';

import { Task, toggleTaskCompletion } from '@/lib/api';
import { useState } from 'react';

interface TaskListProps {
  tasks: Task[];
}

export function TaskList({ tasks }: TaskListProps) {
  const [localTasks, setLocalTasks] = useState<Task[]>(tasks);

  const handleToggle = async (id: string) => {
    try {
      const result = await toggleTaskCompletion(id);
      if (result?.task) {
        setLocalTasks(prev =>
          prev.map(task =>
            task.id === id ? result.task : task
          )
        );
      }
    } catch (error) {
      console.error('Error toggling task:', error);
    }
  };

  return (
    <ul className="divide-y divide-gray-200">
      {localTasks.map((task) => (
        <li key={task.id} className="py-4">
          <div className="flex items-center">
            <input
              type="checkbox"
              checked={task.completed}
              onChange={() => handleToggle(task.id)}
              className="h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
            />
            <div className="ml-3">
              <p className={`text-sm font-medium ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                {task.title}
              </p>
              {task.description && (
                <p className="text-sm text-gray-500">{task.description}</p>
              )}
              <p className="text-xs text-gray-400 mt-1">
                Created: {new Date(task.createdAt).toLocaleDateString()}
              </p>
            </div>
          </div>
        </li>
      ))}
    </ul>
  );
}