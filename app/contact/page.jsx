import TextPage from '@/components/TextPage';
import { SITE_NAME, EMAIL, pageMeta } from '@/lib/site';
export const metadata = pageMeta({ title: `Request a template | ${SITE_NAME}`, description: 'Ask for a new printable or a custom template made for you: planners, chore charts, budget sheets, calendars and cards.', path: 'contact/' });
export default function Contact() {
  return (<TextPage title="Request a template">
    <p>Want a printable we don't have yet, or a <b>custom template</b> made just for you? Planners with your own sections, a chore chart with your kids' names, a budget sheet for your categories, a calendar with your family's birthdays, or worksheets for your class.</p>
    <p>Email us at <a href={`mailto:${EMAIL}?subject=Template%20request`}><b>{EMAIL}</b></a> and tell us:</p>
    <ul><li>What you'd like (for example, a weekly planner or a chore chart)</li><li>What should be on it</li><li>Any colors or style you like</li></ul>
    <p>We read every message and add the most-requested ideas to the site for free.</p>
  </TextPage>);
}
