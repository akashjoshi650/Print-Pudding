import Link from 'next/link';
import Card from '@/components/Card';
import Ad from '@/components/Ad';
import { SITE_URL, SITE_NAME, products, bySlug, catBySlug, ld, crumbs, pageMeta } from '@/lib/site';

export const dynamicParams = false;
export function generateStaticParams() { return products.map((p) => ({ slug: p.slug })); }
export async function generateMetadata({ params }) {
  const { slug } = await params; const p = bySlug[slug];
  return pageMeta({ title: `${p.title} (Free Printable PDF) | ${SITE_NAME}`, description: `${p.short} Free PDF download, print at home.`, path: `p/${slug}/`, image: slug, type: 'article' });
}
export default async function Product({ params }) {
  const { slug } = await params; const p = bySlug[slug]; const c = catBySlug[p.cat];
  const rel = products.filter((q) => q.cat === p.cat && q.slug !== slug).slice(0, 4);
  const pin = `https://www.pinterest.com/pin/create/button/?url=${encodeURIComponent(`${SITE_URL}/p/${slug}/`)}&media=${encodeURIComponent(`${SITE_URL}/img/${slug}.jpg`)}&description=${encodeURIComponent(p.title)}`;
  return (<>
    <script type="application/ld+json" dangerouslySetInnerHTML={ld(crumbs([['Home', ''], [c.name, `c/${c.slug}/`], [p.title, `p/${slug}/`]]))} />
    <script type="application/ld+json" dangerouslySetInnerHTML={ld({ '@context': 'https://schema.org', '@type': 'CreativeWork', name: p.title, description: p.long, url: `${SITE_URL}/p/${slug}/`, image: `${SITE_URL}/img/${slug}.jpg`, isAccessibleForFree: true, inLanguage: 'en', keywords: [...p.tags, 'free printable', 'pdf'].join(', '), encoding: p.files.map((f) => ({ '@type': 'MediaObject', name: f.label, encodingFormat: 'application/pdf', contentUrl: `${SITE_URL}/files/${f.path}` })), publisher: { '@type': 'Organization', name: SITE_NAME } })} />
    <section className="wrap prod" style={{ '--c': c.color }}>
      <div className="crumbs"><Link href="/">Home</Link> / <Link href={`/c/${c.slug}/`}>{c.name}</Link></div>
      <div className="pgrid"><div className="pimg"><img src={`/img/${slug}.webp`} alt={`${p.title} printable preview`} width={p.w} height={p.h} fetchPriority="high" /></div>
        <div className="pinfo"><span className="tag">{c.name}</span><h1>{p.title}</h1><p className="lead">{p.short}</p><p>{p.long}</p>
          <div className="dls">
            {p.design && <Link className="btn" href={`/make/?d=${p.design}`}>Personalise this card</Link>}
            {p.files.length > 1 && <p className="pick">Choose a color:</p>}
            {p.files.map((f) => <a key={f.path} className="btn dl" href={`/files/${f.path}`} download>{p.files.length > 1 ? f.label : (p.design ? 'Download printable PDF' : 'Download free PDF')}</a>)}
          </div>
          <a className="pin" href={pin} target="_blank" rel="noopener">Save to Pinterest</a>
          <div className="tips"><h2>Printing tips</h2><ul><li>Print on Letter or A4 paper and choose "Fit to page".</li><li>Use card stock for cards, tags and games so they last longer.</li><li>Free for personal and classroom use. Please share a link instead of the file.</li></ul></div>
        </div></div>
      <Ad /><h2>More {c.name.toLowerCase()}</h2><div className="grid">{rel.map((q) => <Card key={q.slug} p={q} />)}</div>
    </section>
  </>);
}
