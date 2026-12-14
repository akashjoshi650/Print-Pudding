import catalog from '@/data/catalog.json';
// Production domain, connected in Vercel (www is primary; the bare domain redirects to it).
export const SITE_URL = 'https://www.printpudding.online';
export const SITE_NAME = 'PrintPudding';
export const EMAIL = 'akashjoshirm.aj@gmail.com';
export const { products, cats, featured } = catalog;
export const bySlug = Object.fromEntries(products.map((p) => [p.slug, p]));
export const catBySlug = Object.fromEntries(cats.map((c) => [c.slug, c]));
export const inCat = (slug) => products.filter((p) => p.cat === slug);
export const ld = (obj) => ({ __html: JSON.stringify(obj).replace(/</g, '\\u003c') });
export const crumbs = (items) => ({
  '@context': 'https://schema.org', '@type': 'BreadcrumbList',
  itemListElement: items.map(([name, path], i) => ({ '@type': 'ListItem', position: i + 1, name, item: `${SITE_URL}/${path}` })),
});
export const pageMeta = ({ title, description, path, image = '2027-wall-calendar', type = 'website' }) => ({
  title, description,
  alternates: { canonical: `${SITE_URL}/${path}` },
  openGraph: { type, siteName: SITE_NAME, url: `${SITE_URL}/${path}`, title, description, images: [{ url: `${SITE_URL}/img/${image}.jpg`, alt: title }] },
  twitter: { card: 'summary_large_image', title, description, images: [`${SITE_URL}/img/${image}.jpg`] },
});
export const PER_PAGE = 30;
export const pageCount = (cat) => Math.max(1, Math.ceil(inCat(cat).length / PER_PAGE));
export const catPath = (cat, n = 1) => (n > 1 ? `c/${cat}/page/${n}/` : `c/${cat}/`);
