'use client';

import Link from 'next/link';
import { useAuth } from '@/components/auth/AuthProvider';
import { SignInForm } from '@/components/auth/SignInForm';
import { SignUpForm } from '@/components/auth/SignUpForm';
import { useEffect, useState } from 'react';

export default function HomePage() {
  const { user, isPending } = useAuth();
  const [userData, setUserData] = useState<any>(null);

  useEffect(() => {
    if (!isPending) {
      setUserData(user);
    }
  }, [user, isPending]);

  if (isPending) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col justify-center py-12 sm:px-6 lg:px-8">
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
          Welcome to Todo App
        </h2>
        <p className="mt-2 text-center text-sm text-gray-600">
          {userData ? `Hello, ${userData.name || userData.email}!` : 'Sign in to your account'}
        </p>
      </div>

      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
        <div className="bg-white py-8 px-4 shadow sm:rounded-lg sm:px-10">
          {!userData ? (
            <>
              <div className="space-y-6">
                <div>
                  <h3 className="text-lg font-medium text-gray-900">Sign In</h3>
                  <SignInForm />
                </div>

                <div className="mt-6 pt-6 border-t border-gray-200">
                  <h3 className="text-lg font-medium text-gray-900">Sign Up</h3>
                  <SignUpForm />
                </div>
              </div>
            </>
          ) : (
            <div className="text-center">
              <p className="mb-6 text-gray-600">You are signed in!</p>
              <Link
                href="/tasks"
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
              >
                Go to Tasks
              </Link>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}