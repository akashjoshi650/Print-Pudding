import Link from 'next/link';
import Card from '@/components/Card';
import Ad from '@/components/Ad';
import { SITE_URL, SITE_NAME, catBySlug, inCat, ld, crumbs, pageMeta, PER_PAGE, pageCount, catPath } from '@/lib/site';

export function categoryMeta(cat, n = 1) {
  const c = catBySlug[cat]; const items = inCat(cat).slice((n - 1) * PER_PAGE, n * PER_PAGE);
  const suffix = n > 1 ? ` (Page ${n})` : '';
  return pageMeta({ title: `Free Printable ${c.name}${suffix} | ${SITE_NAME}`, description: `Free printable ${c.name.toLowerCase()}${n > 1 ? `, page ${n}` : ''}: ${c.desc} Download free PDFs and print at home.`, path: catPath(cat, n), image: items[0].slug });
}

function Pager({ cat, n, total }) {
  if (total < 2) return null;
  return (
    <nav className="pager" aria-label="Pages">
      {n > 1 ? <Link href={`/${catPath(cat, n - 1)}`} rel="prev">‹ Previous</Link> : <span className="off">‹ Previous</span>}
      {Array.from({ length: total }, (_, i) => i + 1).map((k) => k === n
        ? <span key={k} className="cur" aria-current="page">{k}</span>
        : <Link key={k} href={`/${catPath(cat, k)}`}>{k}</Link>)}
      {n < total ? <Link href={`/${catPath(cat, n + 1)}`} rel="next">Next ›</Link> : <span className="off">Next ›</span>}
    </nav>
  );
}

export default function CategoryView({ cat, n = 1 }) {
  const c = catBySlug[cat]; const all = inCat(cat); const total = pageCount(cat);
  const items = all.slice((n - 1) * PER_PAGE, n * PER_PAGE);
  const path = catPath(cat, n);
  const trail = [['Home', ''], [c.name, `c/${cat}/`]]; if (n > 1) trail.push([`Page ${n}`, path]);
  return (<>
    <script type="application/ld+json" dangerouslySetInnerHTML={ld(crumbs(trail))} />
    <script type="application/ld+json" dangerouslySetInnerHTML={ld({ '@context': 'https://schema.org', '@type': 'CollectionPage', name: `Free printable ${c.name.toLowerCase()}${n > 1 ? `, page ${n}` : ''}`, url: `${SITE_URL}/${path}`, hasPart: items.map((p) => ({ '@type': 'CreativeWork', name: p.title, url: `${SITE_URL}/p/${p.slug}/` })) })} />
    <section className="chead" style={{ '--c': c.color }}><div className="wrap"><Link className="crumb" href="/">Home</Link>{n > 1 && <> / <Link className="crumb" href={`/c/${cat}/`}>{c.name}</Link></>}
      <h1>Free printable {c.name.toLowerCase()}{n > 1 && <small className="pg"> · page {n} of {total}</small>}</h1>
      <p>{c.desc} All {all.length} are free to download and print.</p>
      {cat === 'cards' && <p><Link className="btn" href="/make/">Personalise a card online</Link></p>}</div></section>
    <section className="wrap"><div className="grid">{items.flatMap((p, i) => [<Card key={p.slug} p={p} />, ...(i === 5 && items.length > 8 ? [<div key="ad" className="span"><Ad /></div>] : [])])}</div>
      <Pager cat={cat} n={n} total={total} /><Ad /></section>
  </>);
}
