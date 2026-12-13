import Link from 'next/link';
import Card from '@/components/Card';
import Ad from '@/components/Ad';
import { SITE_URL, SITE_NAME, cats, products, featured, bySlug, inCat, ld, pageMeta } from '@/lib/site';

export const metadata = pageMeta({ title: `${SITE_NAME}: Free Printables for Kids, Planners, Calendars and Cards`, description: 'Free printable planners, budget sheets, kids worksheets, 2027 calendars, personalised greeting cards and activity cards. Download and print at home.', path: '' });
const hero = ['2027-wall-calendar', 'morning-routine-chart', 'birthday-balloons-card', 'daily-planner', 'christmas-tree-card'];
const makerDesigns = ['christmas-tree-card', 'birthday-cake-card', 'diwali-diyas-card', 'new-year-2027-fireworks-card'];

export default function Home() {
  const downloads = products.reduce((n, p) => n + p.files.length, 0);
  return (<>
    <script type="application/ld+json" dangerouslySetInnerHTML={ld({ '@context': 'https://schema.org', '@type': 'WebSite', name: SITE_NAME, url: `${SITE_URL}/`, description: 'Free printables for kids, planners, budgets, study, calendars and cards.' })} />
    <section className="hero"><div className="wrap hgrid"><div className="htext">
      <h1>Free printables that make every day a little easier</h1>
      <p>Planners, budget sheets, kids' worksheets, 2027 calendars, cards you can personalise and activity ideas. Download, print and go. No sign-up, no fuss.</p>
      <div className="btns"><Link className="btn" href="/make/">Make a card</Link><Link className="btn alt" href="/c/kids/">Kids activities</Link></div>
      <p className="count"><b>{downloads}</b> free downloads across <b>{cats.length}</b> collections</p></div>
      <div className="collage">{hero.map((s, i) => { const p = bySlug[s]; return <img key={s} src={`/img/${s}.webp`} alt={`${p.title} printable`} className={`s${i}`} width={p.w} height={p.h} {...(i === 0 ? { fetchPriority: 'high' } : { decoding: 'async' })} />; })}</div>
    </div></section>
    <section className="maker-band"><div className="wrap mgrid">
      <div><h2>Make your own card in a minute</h2><p className="lead">Pick a design, type your greeting, message and name, then download it or print it. Christmas, birthdays, Diwali, New Year and more.</p>
        <Link className="btn" href="/make/">Open the card maker</Link></div>
      <div className="mthumbs">{makerDesigns.map((s) => <Link key={s} href={`/make/?d=${bySlug[s].design}`}><img src={`/img/${s}.webp`} alt={bySlug[s].title} width="500" height="700" loading="lazy" /></Link>)}</div>
    </div></section>
    <section className="wrap"><Ad /><h2>Browse the collections</h2>
      <div className="cats">{cats.map((c) => { const first = inCat(c.slug)[0]; return (
        <Link key={c.slug} className="cat" href={`/c/${c.slug}/`} style={{ '--c': c.color }}>
          <img src={`/img/${first.slug}.webp`} alt="" width="86" height="110" loading="lazy" decoding="async" />
          <div><h3>{c.name}</h3><p>{c.desc}</p><span>{inCat(c.slug).length} printables</span></div></Link>); })}</div>
    </section>
    <section className="band"><div className="wrap"><h2>Trending right now</h2>
      <p className="lead">Routine charts, screen-free activities, 2027 calendars and holiday cards are what families are searching for this season.</p>
      <div className="grid">{featured.map((s) => <Card key={s} p={bySlug[s]} />)}</div></div></section>
    <section className="wrap how"><h2>How it works</h2>
      <ol className="steps"><li><b>Pick a printable</b><span>Browse by collection and open any page to see a full preview.</span></li><li><b>Download the PDF</b><span>One click, free, no email needed.</span></li><li><b>Print at home</b><span>Letter size, prints well on A4 too. Use "Fit to page".</span></li></ol><Ad /></section>
  </>);
}
