# Todo App Frontend

This is the frontend for the Todo application built with Next.js and Better Auth.

## Getting Started

First, install the dependencies:

```bash
npm install
```

Then, run the development server:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

## Environment Variables

Create a `.env.local` file in the frontend directory with the following variables:

```env
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-super-secret-key-here
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
```

## Features

- User authentication with Better Auth
- Protected routes for authenticated users
- Task management with CRUD operations
- Clean, responsive UI with Tailwind CSS