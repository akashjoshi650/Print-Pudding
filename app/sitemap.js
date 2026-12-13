import { SITE_URL, cats, products } from '@/lib/site';
export const dynamic = 'force-static';
export default function sitemap() {
  const paths = ['', 'make/', ...cats.map((c) => `c/${c.slug}/`), ...products.map((p) => `p/${p.slug}/`), 'about/', 'contact/', 'privacy-policy/', 'terms/'];
  return paths.map((p) => ({ url: `${SITE_URL}/${p}`, changeFrequency: 'weekly', priority: p === '' ? 1 : p.startsWith('p/') ? 0.8 : 0.6 }));
}
