import { SITE_URL, cats, products, pageCount, catPath } from '@/lib/site';
export const dynamic = 'force-static';
export default function sitemap() {
  const paths = ['', 'make/', ...cats.flatMap((c) => Array.from({ length: pageCount(c.slug) }, (_, i) => catPath(c.slug, i + 1))), ...products.map((p) => `p/${p.slug}/`), 'about/', 'contact/', 'privacy-policy/', 'terms/'];
  return paths.map((p) => ({ url: `${SITE_URL}/${p}`, changeFrequency: 'weekly', priority: p === '' ? 1 : p.startsWith('p/') ? 0.8 : 0.6 }));
}
