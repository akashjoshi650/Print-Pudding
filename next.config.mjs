const cache = (v) => [{ key: 'Cache-Control', value: v }];
/** @type {import('next').NextConfig} */
export default {
  trailingSlash: true,
  images: { unoptimized: true },
  async headers() {
    return [
      { source: '/img/:path*', headers: cache('public, max-age=31536000, immutable') },
      { source: '/cards/:path*', headers: cache('public, max-age=604800') },
      { source: '/files/:path*', headers: cache('public, max-age=604800') },
    ];
  },
};
