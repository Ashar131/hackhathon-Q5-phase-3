/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    domains: [
      'localhost',
      '127.0.0.1',
      'via.placeholder.com',
      'images.unsplash.com',
      'avatars.githubusercontent.com',
      'lh3.googleusercontent.com',
      'platform-lookaside.fbsbx.com'
    ],
    remotePatterns: [
      {
        protocol: 'https',
        hostname: '**'
      },
      {
        protocol: 'http',
        hostname: '**'
      }
    ]
  },
  // Specify the output file tracing root to resolve the multiple lockfiles warning
  outputFileTracingRoot: process.env.VERCEL_PROJECT_ROOT || undefined,
  // Remove output: 'export' since this is a dynamic app that connects to an API
  // trailingSlash: true, // Only use this if needed for specific routing requirements

  // Configure webpack to avoid eval-based source maps that trigger CSP violations
  webpack: (config, { dev, isServer }) => {
    // Configure source maps to avoid 'eval' in both dev and prod environments
    if (dev) {
      // In development, use cheap-module-source-map to avoid eval while keeping good debugging
      config.devtool = 'cheap-module-source-map';
    } else {
      // In production, use hidden-source-map to avoid exposing source code while avoiding eval
      config.devtool = 'hidden-source-map';
    }

    // Additional optimization to prevent eval usage
    if (!isServer) {
      // Client-side optimizations
      config.optimization.minimizer = config.optimization.minimizer || [];
    }

    return config;
  },

  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'X-Content-Type-Options',
            value: 'nosniff',
          },
          {
            key: 'X-Frame-Options',
            value: 'DENY',
          },
          {
            key: 'X-XSS-Protection',
            value: '1; mode=block',
          },
          {
            key: 'Referrer-Policy',
            value: 'strict-origin-when-cross-origin',
          },
        ],
      },
    ];
  },
};

module.exports = nextConfig;