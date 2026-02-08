/** @type {import('next').NextConfig} */
module.exports = {
  experimental: {
    // serverActions is now enabled by default in Next.js 14+
  },
  env: {
    NEXT_PUBLIC_BETTER_AUTH_URL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:3000',
    BETTER_AUTH_SECRET: process.env.BETTER_AUTH_SECRET || 'your-secret-key-here',
  },
};