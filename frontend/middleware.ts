import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export async function middleware(request: NextRequest) {
  // Protect routes that start with /tasks (our protected routes)
  if (request.nextUrl.pathname.startsWith('/tasks')) {
    // Get session token from cookies
    const token = request.cookies.get('better-auth.session_token')?.value;

    if (!token) {
      // Redirect to home if not authenticated
      return NextResponse.redirect(new URL('/', request.url));
    }
  }

  return NextResponse.next();
}

export const config = {
  matcher: ['/tasks/:path*'], // Match all subroutes under /tasks
};