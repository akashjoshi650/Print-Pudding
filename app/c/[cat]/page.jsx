import CategoryView, { categoryMeta } from '@/components/CategoryView';
import { cats } from '@/lib/site';

export const dynamicParams = false;
export function generateStaticParams() { return cats.map((c) => ({ cat: c.slug })); }
export async function generateMetadata({ params }) { const { cat } = await params; return categoryMeta(cat); }
export default async function Category({ params }) { const { cat } = await params; return <CategoryView cat={cat} />; }
