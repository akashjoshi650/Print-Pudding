import TextPage from '@/components/TextPage';
import { SITE_NAME, EMAIL, pageMeta } from '@/lib/site';
export const metadata = pageMeta({ title: `Privacy policy | ${SITE_NAME}`, description: `Privacy policy for ${SITE_NAME}.`, path: 'privacy-policy/' });
export default function Privacy() {
  return (<TextPage title="Privacy policy">
    <p>Last updated: 13 December 2026</p>
    <h2>What we collect</h2><p>{SITE_NAME} does not ask you to create an account or give us your email to download anything. If you email us, we use your email address only to reply to you. Like most websites, our hosting provider keeps standard server logs (such as IP address, browser type and pages visited) for security and performance.</p>
    <h2>Card maker</h2><p>Text you type into the card maker stays in your browser. It is not sent to us or stored on our servers.</p>
    <h2>Advertising and cookies</h2><p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet. You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads">Google Ads Settings</a>. You can also visit <a href="https://www.aboutads.info">www.aboutads.info</a> to opt out of some third-party vendors' cookies. Visitors in the EEA, UK and Switzerland are shown a consent message before personalised ads are used.</p>
    <h2>Analytics</h2><p>We may use privacy-friendly analytics to understand which printables are popular. This data is aggregated and not used to identify you.</p>
    <h2>Children</h2><p>Our kids' printables are made for parents and teachers to print. The site is not directed at children, and we do not knowingly collect personal information from children.</p>
    <h2>Contact</h2><p>Questions about this policy: {EMAIL}.</p>
  </TextPage>);
}
