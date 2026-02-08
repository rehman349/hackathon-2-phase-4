'use client';

import { createContext, useContext, useEffect, useState, useCallback } from 'react';

// Assuming user information will be part of the session
interface User {
  id: string;
  email: string;
  name?: string;
  // Add other user fields as per your UserResponse schema
}

interface AuthContextType {
  user: User | null;
  signIn: (email: string, password: string) => Promise<any>;
  signUp: (email: string, password: string, name?: string) => Promise<any>;
  signOut: () => Promise<void>;
  isPending: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isPending, setIsPending] = useState(true);

  const fetchCurrentUser = useCallback(async () => {
    setIsPending(true);
    try {
      const res = await fetch(`${API_BASE_URL}/auth/me`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include', // Important for sending cookies/JWT
      });

      if (res.ok) {
        const userData: User = await res.json();
        setUser(userData);
      } else {
        setUser(null);
      }
    } catch (error) {
      console.error("Failed to fetch current user:", error);
      setUser(null);
    } finally {
      setIsPending(false);
    }
  }, []);

  useEffect(() => {
    fetchCurrentUser();
  }, [fetchCurrentUser]);

  const signIn = async (email: string, password: string) => {
    setIsPending(true);
    try {
      const res = await fetch(`${API_BASE_URL}/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include',
        body: JSON.stringify({ email, password }),
      });

      const data = await res.json();

      if (res.ok) {
        await fetchCurrentUser(); // Refresh user state on successful login
        return { success: true, user: data.user_id }; // Assuming login returns user_id
      } else {
        return { error: data };
      }
    } catch (error: any) {
      return { error: { message: error.message || 'An error occurred during sign in.' } };
    } finally {
      setIsPending(false);
    }
  };

  const signUp = async (email: string, password: string, name?: string) => {
    setIsPending(true);
    try {
      const res = await fetch(`${API_BASE_URL}/auth/sign-up/email`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include',
        body: JSON.stringify({ email, password, name }),
      });

      const data = await res.json();

      if (res.ok) {
        await fetchCurrentUser(); // Refresh user state on successful sign-up
        return { success: true, user: data };
      } else {
        return { error: data };
      }
    } catch (error: any) {
      return { error: { message: error.message || 'An error occurred during sign up.' } };
    } finally {
      setIsPending(false);
    }
  };

  const signOut = async () => {
    setIsPending(true);
    try {
      const res = await fetch(`${API_BASE_URL}/auth/logout`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include',
      });

      if (res.ok) {
        setUser(null); // Clear user state immediately
        return { success: true };
      } else {
        const errorData = await res.json();
        return { error: errorData };
      }
    } catch (error: any) {
      return { error: { message: error.message || 'An error occurred during sign out.' } };
    } finally {
      setIsPending(false);
    }
  };

  return (
    <AuthContext.Provider value={{ user, signIn, signUp, signOut, isPending }}>
      {children}
    </AuthContext.Provider>
  );
}

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};