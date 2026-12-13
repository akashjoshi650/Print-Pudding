import TextPage from '@/components/TextPage';
import { SITE_NAME, pageMeta } from '@/lib/site';
export const metadata = pageMeta({ title: `About | ${SITE_NAME}`, description: `About ${SITE_NAME}: free printables made for families, students and planners.`, path: 'about/' });
export default function About() {
  return (<TextPage title="About">
    <p>{SITE_NAME} makes simple, good-looking printables that help families, students and busy people get organised and have fun away from screens.</p>
    <p>Every design is made by us. All printables are free for personal and classroom use. The site is supported by ads, which keeps every download free.</p>
  </TextPage>);
}
