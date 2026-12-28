import { defineConfig } from 'astro/config';

function normalizeBasePath(raw) {
  if (!raw || raw === '/') return '/';
  let out = raw.trim();
  if (!out.startsWith('/')) out = `/${out}`;
  if (!out.endsWith('/')) out = `${out}/`;
  return out;
}

export default defineConfig({
  site: process.env.SITE_URL || 'https://www.andreschirinos.com',
  base: normalizeBasePath(process.env.BASE_PATH || '/dossier_udape/'),
  output: 'static',
  trailingSlash: 'always',
  server: {
    allowedHosts: ['.trycloudflare.com'],
  },
});
