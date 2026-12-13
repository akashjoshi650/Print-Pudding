import CardMaker from '@/components/CardMaker';
import designs from '@/data/designs.json';
import { SITE_URL, SITE_NAME, pageMeta, ld } from '@/lib/site';
export const metadata = pageMeta({ title: `Free Card Maker: Personalise and Print Greeting Cards | ${SITE_NAME}`, description: 'Make your own Christmas, birthday, Diwali, New Year, thank you and Valentine cards. Pick a design, add your message and name, then download or print for free.', path: 'make/', image: 'christmas-tree-card' });
export default function Make() {
  return (<>
    <script type="application/ld+json" dangerouslySetInnerHTML={ld({ '@context': 'https://schema.org', '@type': 'WebApplication', name: `${SITE_NAME} Card Maker`, url: `${SITE_URL}/make/`, applicationCategory: 'DesignApplication', operatingSystem: 'Any', offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' } })} />
    <section className="chead" style={{ '--c': '#9b5de5' }}><div className="wrap"><h1>Make your own card</h1><p>Pick a design, type your greeting, message and name, then download or print it. Free, and nothing you type leaves your browser.</p></div></section>
    <CardMaker designs={designs} />
  </>);
}
