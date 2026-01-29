import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(request: NextRequest) {
  const response = NextResponse.next();

  // Set Content Security Policy header based on environment
  const isDevelopment = process.env.NODE_ENV === 'development';

  // Construct CSP header
  let cspHeader = '';

  if (isDevelopment) {
    // In development, allow more flexibility for hot-reload and debugging
    // Use 'unsafe-eval' and 'unsafe-inline' styles only when absolutely necessary for development tools
    cspHeader = `
      default-src 'self' http: https: data: ws: wss:;
      script-src 'self' 'unsafe-inline' 'unsafe-eval' blob:;  /* unsafe-eval needed for development tools like Next.js */
      style-src 'self' 'unsafe-inline' https: data: 'unsafe-hashes' 'sha256-*';  /* unsafe-inline and hashes needed for Tailwind JIT */
      img-src 'self' blob: data: https: data:;
      font-src 'self' https: data:;
      connect-src 'self' http: https: ws: wss:;
      frame-src 'self' https:;
      object-src 'none';
      base-uri 'self';
      form-action 'self';
      frame-ancestors 'none';
      block-all-mixed-content;
    `.replace(/\s{2,}/g, ' ').trim();
  } else {
    // In production, enforce strict CSP without unsafe-eval but allow Tailwind styles
    cspHeader = `
      default-src 'self';
      script-src 'self' 'unsafe-inline';  /* unsafe-inline needed for Next.js dynamic imports */
      style-src 'self' 'unsafe-inline' https: data: 'unsafe-hashes' 'sha256-*';  /* unsafe-inline and hashes needed for Tailwind */
      img-src 'self' blob: data: https: ;
      font-src 'self' https: data: ;
      connect-src 'self' https: wss: ;
      frame-src 'self' https: ;
      object-src 'none';
      base-uri 'self';
      form-action 'self';
      frame-ancestors 'none';
      block-all-mixed-content;
      upgrade-insecure-requests;
    `.replace(/\s{2,}/g, ' ').trim();
  }

  response.headers.set('Content-Security-Policy', cspHeader);

  // Additional security headers
  response.headers.set('X-Content-Type-Options', 'nosniff');
  response.headers.set('X-Frame-Options', 'DENY');
  response.headers.set('X-XSS-Protection', '1; mode=block');
  response.headers.set('Referrer-Policy', 'strict-origin-when-cross-origin');

  return response;
}

// Apply middleware to all routes
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    {
      source: '/((?!api|_next/static|_next/image|favicon.ico).*)',
      missing: [
        { type: 'header', key: 'next-router-prefetch' },
        { type: 'header', key: 'purpose', value: 'prefetch' },
      ],
    },
  ],
};