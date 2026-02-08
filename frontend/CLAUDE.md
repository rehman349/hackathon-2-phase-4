# Frontend Guidelines

## Tech Stack
- Next.js 16+ with App Router
- TypeScript
- Tailwind CSS for styling
- Better Auth for authentication
- Server components by default, Client components only when needed

## Architecture
- API calls go through centralized client in `/lib/api.ts`
- Automatically attach JWT token from Better Auth session to every request
- Protected layouts for authenticated routes
- Server-side rendering where possible

## File Structure
- `/app` - Next.js App Router pages
- `/lib/api.ts` - Centralized API client
- `/components` - Reusable UI components
- `/hooks` - Custom React hooks

## Best Practices
- Use server components for data fetching when possible
- Client components only when interactivity is needed
- Type-safe API calls
- Consistent error handling
- Proper loading states