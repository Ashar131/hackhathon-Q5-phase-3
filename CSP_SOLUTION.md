# Content Security Policy (CSP) Configuration

This document explains how Content Security Policy is configured in this Next.js application to prevent both `eval` usage errors and inline style violations while maintaining development functionality.

## Problems Addressed

The application was showing CSP errors related to:

1. Eval usage: "Content Security Policy of your site blocks the use of 'eval' in JavaScript"
2. Inline styles: "Applying inline style violates the following Content Security Policy directive"

Causes:
- Next.js development mode using eval-based source maps
- Tailwind CSS JIT compiler injecting dynamic styles
- CSP headers blocking inline styles for security

## Solution

### 1. Webpack Configuration

Updated `next.config.js` to use safer source map types:
- Development: `cheap-module-source-map` (avoids eval while keeping good debugging)
- Production: `hidden-source-map` (avoids eval and doesn't expose source maps)

### 2. CSP Headers with Style Support

Configured in `middleware.ts` with proper `style-src` directives:
- Added `'unsafe-hashes' 'sha256-*'` to support Tailwind's dynamic styles
- Maintains `'unsafe-inline'` for development and production compatibility
- Development: Allows `'unsafe-eval'` for development tools
- Production: Strict CSP without `'unsafe-eval'` but with style support

### 3. Environment-Based Approach

The middleware automatically adjusts CSP based on `NODE_ENV`:
- Development: More permissive to allow development tools
- Production: Strict security with Tailwind style support

## Files Modified

- `frontend/next.config.js` - Webpack configuration for source maps and security headers
- `frontend/middleware.ts` - CSP header configuration with style-src improvements
- `frontend/src/utils/security.ts` - Security utilities
- `frontend/src/utils/csp-monitor.ts` - CSP violation monitoring

## Security Considerations

- Production builds do not allow `unsafe-eval` in CSP (except development)
- Inline styles are allowed but with proper CSP directives for Tailwind
- Dynamic code evaluation is prevented programmatically
- CSP violations are logged in development for debugging

## Testing

To verify the fix:
1. Run the application in development mode (`npm run dev`)
2. Run a production build (`npm run build && npm run start`)
3. Check browser console for CSP violations
4. Verify Tailwind styles render correctly