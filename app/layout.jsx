import Link from 'next/link';
import { SpeedInsights } from '@vercel/speed-insights/next';
import './globals.css';
import { fredoka, nunito, greatVibes, dmSerif } from './fonts';
import { SITE_URL, SITE_NAME, cats, ld } from '@/lib/site';

export const metadata = {
  metadataBase: new URL(SITE_URL),
  title: `${SITE_NAME}: Free Printables for Kids, Planners, Calendars and Cards`,
  description: 'Free printable planners, budget sheets, kids worksheets, 2027 calendars, greeting cards and activity cards. Download and print at home.',
  robots: { index: true, follow: true, 'max-image-preview': 'large' },
  icons: { icon: [{ url: '/favicon.svg', type: 'image/svg+xml' }, { url: '/favicon-32.png', sizes: '32x32' }], apple: '/apple-touch-icon.png' },
  manifest: '/site.webmanifest',
  other: { 'google-adsense-account': 'ca-pub-6418600970208126' },
};
export const viewport = { themeColor: '#ffd84d' };

const Logo = () => (<Link className="logo" href="/"><img className="mark" src="/favicon.svg" alt="" width="30" height="30" />{SITE_NAME}</Link>);

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={`${fredoka.variable} ${nunito.variable} ${greatVibes.variable} ${dmSerif.variable}`}>
      <head>
        {/* Google AdSense (auto ads) */}
        <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6418600970208126" crossOrigin="anonymous" />
      </head>
      <body>
        <script type="application/ld+json" dangerouslySetInnerHTML={ld({ '@context': 'https://schema.org', '@type': 'Organization', name: SITE_NAME, url: `${SITE_URL}/`, logo: `${SITE_URL}/apple-touch-icon.png` })} />
        <header className="top"><div className="wrap"><Logo />
          <nav className="scroll">
            <Link href="/make/" className="hot">Card maker</Link>
            {cats.map((c) => <Link key={c.slug} href={`/c/${c.slug}/`}>{c.name}</Link>)}
          </nav></div></header>
        <main>{children}</main>
        <footer><div className="wrap"><div><Logo /><p>Free printables for busy families, students and planners. Print at home, as many times as you like.</p></div>
          <div className="flinks"><Link href="/make/">Card maker</Link><Link href="/about/">About</Link><Link href="/contact/">Request a template</Link><Link href="/privacy-policy/">Privacy policy</Link><Link href="/terms/">Terms of use</Link></div></div>
          <div className="wrap small">© {new Date().getFullYear()} {SITE_NAME}. Free for personal and classroom use.</div></footer>
        <SpeedInsights />
      </body>
    </html>
  );
}
