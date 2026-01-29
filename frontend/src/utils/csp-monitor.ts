/**
 * CSP Violation Monitor
 * This script helps detect CSP violations in development
 */

if (typeof window !== 'undefined' && process.env.NODE_ENV === 'development') {
  // Listen for CSP violations in development
  const handleSecurityPolicyViolation = (e: SecurityPolicyViolationEvent) => {
    console.warn('CSP Violation:', {
      documentURI: e.documentURI,
      violatedDirective: e.violatedDirective,
      effectiveDirective: e.effectiveDirective,
      originalPolicy: e.originalPolicy,
      blockedURI: e.blockedURI,
      statusCode: e.statusCode,
      sample: e.sample // This often contains the violating code
    });
  };

  // Add event listener for CSP violations
  window.addEventListener('securitypolicyviolation', handleSecurityPolicyViolation);

  // Clean up listener on unmount
  // In a real app, you'd want to remove this listener appropriately
  // This is just for development monitoring
}

// Override eval in development to provide warnings
if (process.env.NODE_ENV === 'development') {
  // Store original eval to avoid complete blocking during development
  const originalEval = eval;

  // We won't actually override eval here since it can break development tools
  // Instead, we'll just make sure our webpack config prevents eval source maps
}