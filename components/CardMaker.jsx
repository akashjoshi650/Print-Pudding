'use client';
import { useEffect, useRef, useState } from 'react';
import { drawCard, FONTS, DEFAULTS } from '@/lib/cardRender';
import { fredoka, nunito, greatVibes, dmSerif } from '@/app/fonts';

const OCC = { christmas: 'Christmas', birthday: 'Birthday', 'thank-you': 'Thank you', 'new-year': 'New Year', diwali: 'Diwali', congratulations: 'Congrats', valentine: "Valentine's", anniversary: 'Anniversary', 'get-well': 'Get well', 'new-baby': 'New baby', graduation: 'Graduation', eid: 'Eid', holi: 'Holi', rakhi: 'Rakhi', 'mothers-day': "Mother's Day", 'fathers-day': "Father's Day", easter: 'Easter', halloween: 'Halloween', thanksgiving: 'Thanksgiving', hanukkah: 'Hanukkah', 'lunar-new-year': 'Lunar New Year', 'st-patricks': "St. Patrick's", 'ganesh-chaturthi': 'Ganesh Chaturthi', navratri: 'Navratri', sankranti: 'Sankranti', ramadan: 'Ramadan', wedding: 'Wedding', friendship: 'Friendship', 'good-luck': 'Good luck' };
const FAM = { script: greatVibes.style.fontFamily, playful: fredoka.style.fontFamily, elegant: dmSerif.style.fontFamily, body: nunito.style.fontFamily };
const SWATCH = ['#ffffff', '#1d1d2c', '#b3202a', '#1f6b3a', '#ffd23f', '#8338ec', '#ff006e'];

export default function CardMaker({ designs }) {
  const keys = Object.keys(designs);
  const [key, setKey] = useState(keys[0]);
  const [occ, setOcc] = useState('all');
  const d = designs[key];
  const [t, setT] = useState(() => ({ ...DEFAULTS[d.occ], greeting: d.greet, color: '', size: 1 }));
  const [ready, setReady] = useState(false);
  const [url, setUrl] = useState('');
  const cv = useRef(null), imgs = useRef({});

  const pick = (k, fresh) => {
    const nd = designs[k]; setKey(k);
    if (fresh || nd.occ !== designs[key].occ) setT({ ...DEFAULTS[nd.occ], greeting: nd.greet, color: '', size: 1 });
    else setT((o) => ({ ...o, color: '' }));
  };
  useEffect(() => {
    const q = new URLSearchParams(location.search).get('d');
    if (q && designs[q]) pick(q, true);
    Promise.all(Object.values(FAM).flatMap((f) => [document.fonts.load(`400 40px ${f}`), document.fonts.load(`700 40px ${f}`)])).finally(() => setReady(true));
  }, []);
  useEffect(() => {
    let live = true;
    const run = (img) => { if (!live || !cv.current) return; drawCard(cv.current.getContext('2d'), img, d, t, 1000, 1400, FAM); };
    const img = imgs.current[key] || Object.assign(new Image(), { src: `/cards/${key}.svg` });
    imgs.current[key] = img;
    if (img.complete && img.naturalWidth) run(img); else img.onload = () => run(img);
    return () => { live = false; };
  }, [key, t, ready]);

  const hiRes = async () => {
    const c = document.createElement('canvas'); c.width = 1500; c.height = 2100;
    const img = imgs.current[key]; await img.decode().catch(() => {});
    drawCard(c.getContext('2d'), img, d, t, 1500, 2100, FAM); return c;
  };
  const download = async () => {
    const c = await hiRes();
    c.toBlob((b) => { const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `${key}-card-printpudding.png`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); }, 'image/png');
  };
  const print = async () => { const c = await hiRes(); setUrl(c.toDataURL('image/png')); setTimeout(() => window.print(), 300); };
  const set = (k) => (e) => setT((o) => ({ ...o, [k]: e.target.type === 'range' ? +e.target.value : e.target.value }));
  const shown = keys.filter((k) => occ === 'all' || designs[k].occ === occ);

  return (
    <section className="wrap maker">
      <div className="chips" role="tablist">
        {['all', ...Object.keys(OCC)].map((o) => <button key={o} className={occ === o ? 'on' : ''} onClick={() => setOcc(o)}>{o === 'all' ? 'All designs' : OCC[o]}</button>)}
      </div>
      <div className="designs">
        {shown.map((k) => <button key={k} className={k === key ? 'on' : ''} onClick={() => pick(k)} aria-label={designs[k].name}><img src={`/cards/${k}.svg`} alt="" width="100" height="140" loading="lazy" /></button>)}
      </div>
      <div className="mk">
        <div className="canvas-wrap"><canvas ref={cv} width="1000" height="1400" aria-label="Card preview" /></div>
        <div className="fields">
          <h2>{d.name}</h2>
          <label>Greeting<input value={t.greeting} maxLength={60} onChange={set('greeting')} /></label>
          <label>Message<textarea rows={3} value={t.message} maxLength={220} onChange={set('message')} /></label>
          <label>From<input value={t.from} maxLength={60} onChange={set('from')} /></label>
          <div className="row">
            <label>Font<select value={t.font} onChange={set('font')}>{Object.entries(FONTS).map(([k, f]) => <option key={k} value={k}>{f.label}</option>)}</select></label>
            <label>Text size<input type="range" min="0.6" max="1.3" step="0.05" value={t.size} onChange={set('size')} /></label>
          </div>
          <div className="sw"><span>Text color</span>
            <button className={!t.color ? 'on auto' : 'auto'} onClick={() => setT((o) => ({ ...o, color: '' }))}>Auto</button>
            {SWATCH.map((c) => <button key={c} className={t.color === c ? 'on' : ''} style={{ background: c }} aria-label={`Color ${c}`} onClick={() => setT((o) => ({ ...o, color: c }))} />)}
            <input type="color" value={t.color || d.col} onChange={set('color')} aria-label="Custom color" />
          </div>
          <div className="btns"><button className="btn" onClick={download}>Download image</button><button className="btn alt" onClick={print}>Print card</button></div>
          <p className="note">Prints at 5 × 7 inches. In the print window you can also choose "Save as PDF".</p>
        </div>
      </div>
      {url && <img className="print-only" src={url} alt="" />}
    </section>
  );
}
