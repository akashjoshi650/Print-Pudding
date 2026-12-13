import TextPage from '@/components/TextPage';
import { SITE_NAME, pageMeta } from '@/lib/site';
export const metadata = pageMeta({ title: `Terms of use | ${SITE_NAME}`, description: `Terms of use for ${SITE_NAME}.`, path: 'terms/' });
export default function Terms() {
  return (<TextPage title="Terms of use">
    <p>All printables on this site are free for personal, home and classroom use. You may not sell them, redistribute the files, or upload them to other websites. You are welcome to share a link to any page.</p>
    <p>Cards you personalise with the card maker are yours to print and send.</p>
    <p>The printables are provided as they are, without warranty.</p>
  </TextPage>);
}
