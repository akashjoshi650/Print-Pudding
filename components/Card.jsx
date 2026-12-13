import Link from 'next/link';
import { catBySlug } from '@/lib/site';
export default function Card({ p }) {
  const c = catBySlug[p.cat];
  return (
    <Link className="card" href={`/p/${p.slug}/`} style={{ '--c': c.color }}>
      <div className="thumb">
        <img className={p.w > p.h ? 'land' : 'port'} src={`/img/${p.slug}.webp`} alt={`${p.title} preview`} width={p.w} height={p.h} loading="lazy" decoding="async" />
      </div>
      <div className="cbody"><span className="tag">{c.name}</span><h3>{p.title}</h3><p>{p.short}</p></div>
    </Link>
  );
}
