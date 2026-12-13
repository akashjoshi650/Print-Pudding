import Link from 'next/link';
import Card from '@/components/Card';
import Ad from '@/components/Ad';
import { SITE_URL, SITE_NAME, cats, catBySlug, inCat, ld, crumbs, pageMeta } from '@/lib/site';

export const dynamicParams = false;
export function generateStaticParams() { return cats.map((c) => ({ cat: c.slug })); }
export async function generateMetadata({ params }) {
  const { cat } = await params; const c = catBySlug[cat];
  return pageMeta({ title: `Free Printable ${c.name} | ${SITE_NAME}`, description: `Free printable ${c.name.toLowerCase()}: ${c.desc} Download free PDFs and print at home.`, path: `c/${cat}/`, image: inCat(cat)[0].slug });
}
export default async function Category({ params }) {
  const { cat } = await params; const c = catBySlug[cat]; const items = inCat(cat);
  return (<>
    <script type="application/ld+json" dangerouslySetInnerHTML={ld(crumbs([['Home', ''], [c.name, `c/${cat}/`]]))} />
    <script type="application/ld+json" dangerouslySetInnerHTML={ld({ '@context': 'https://schema.org', '@type': 'CollectionPage', name: `Free printable ${c.name.toLowerCase()}`, url: `${SITE_URL}/c/${cat}/`, hasPart: items.map((p) => ({ '@type': 'CreativeWork', name: p.title, url: `${SITE_URL}/p/${p.slug}/` })) })} />
    <section className="chead" style={{ '--c': c.color }}><div className="wrap"><Link className="crumb" href="/">Home</Link><h1>Free printable {c.name.toLowerCase()}</h1>
      <p>{c.desc} All {items.length} are free to download and print.</p>
      {cat === 'cards' && <p><Link className="btn" href="/make/">Personalise a card online</Link></p>}</div></section>
    <section className="wrap"><div className="grid">{items.flatMap((p, i) => [<Card key={p.slug} p={p} />, ...(i === 5 && items.length > 8 ? [<div key="ad" className="span"><Ad /></div>] : [])])}</div><Ad /></section>
  </>);
}
