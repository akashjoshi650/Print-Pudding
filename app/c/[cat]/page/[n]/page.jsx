import CategoryView, { categoryMeta } from '@/components/CategoryView';
import { cats, pageCount } from '@/lib/site';

export const dynamicParams = false;
export function generateStaticParams() {
  return cats.flatMap((c) => Array.from({ length: pageCount(c.slug) - 1 }, (_, i) => ({ cat: c.slug, n: String(i + 2) })));
}
export async function generateMetadata({ params }) { const { cat, n } = await params; return categoryMeta(cat, Number(n)); }
export default async function CategoryPage({ params }) { const { cat, n } = await params; return <CategoryView cat={cat} n={Number(n)} />; }
