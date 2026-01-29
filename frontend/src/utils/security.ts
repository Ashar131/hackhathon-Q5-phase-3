/**
 * Security utilities to prevent CSP violations
 */

/**
 * Safely evaluate code without triggering CSP violations
 * This is a wrapper that prevents direct eval usage
 */
export function safeEval(code: string, context?: any): any {
  // In production, throw an error to prevent eval usage
  if (process.env.NODE_ENV === 'production') {
    throw new Error('Direct code evaluation is not allowed in production for security reasons');
  }

  // In development, we still avoid eval but allow debugging tools to work
  // This function is meant to be a placeholder for any eval-like functionality
  console.warn('safeEval called - consider removing this for production security');
  return null;
}

/**
 * Safe alternative to Function constructor
 */
export function safeFunction(...args: string[]): Function | null {
  if (process.env.NODE_ENV === 'production') {
    throw new Error('Dynamic function creation is not allowed in production for security reasons');
  }

  console.warn('safeFunction called - consider removing this for production security');
  return null;
}

/**
 * Sanitize script content to prevent XSS
 */
export function sanitizeScriptContent(content: string): string {
  // Remove dangerous patterns
  return content
    .replace(/eval\s*\(/gi, '') // Remove eval calls
    .replace(/Function\s*\(/gi, '') // Remove Function constructor
    .replace(/setTimeout\s*\(\s*["']/gi, 'setTimeout(') // Prevent string-based setTimeout
    .replace(/setInterval\s*\(\s*["']/gi, 'setInterval('); // Prevent string-based setInterval
}

/**
 * Check if running in an environment where eval is restricted
 */
export function isEvalRestricted(): boolean {
  // In production builds with CSP, eval is typically restricted
  return process.env.NODE_ENV === 'production';
}