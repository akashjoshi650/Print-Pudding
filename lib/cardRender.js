// Shared card renderer: used by the card maker and to generate the printable PDFs.
export const FONTS = {
  script: { label: 'Script', family: '"Great Vibes"', weight: '400', scale: 1.25 },
  playful: { label: 'Playful', family: 'Fredoka', weight: '700', scale: 1 },
  elegant: { label: 'Elegant', family: '"DM Serif Display"', weight: '400', scale: 1 },
};
function wrap(ctx, text, maxW) {
  const out = [];
  for (const para of String(text).split('\n')) {
    let line = '';
    for (const w of para.split(/\s+/).filter(Boolean)) {
      const t = line ? line + ' ' + w : w;
      if (ctx.measureText(t).width > maxW && line) { out.push(line); line = w; } else line = t;
    }
    out.push(line);
  }
  return out;
}
export function drawCard(ctx, img, design, t, W = 1000, H = 1400, fam = {}) {
  const body = fam.body || 'Nunito';
  const k = W / 500;
  ctx.clearRect(0, 0, W, H);
  ctx.drawImage(img, 0, 0, W, H);
  const [ax0, ay0, ax1, ay1] = design.area.map(v => v * k);
  const aw = ax1 - ax0, ah = ay1 - ay0;
  const f0 = FONTS[t.font] || FONTS.playful; const f = { ...f0, family: fam[t.font] || f0.family };
  const color = t.color || design.col;
  const fit = (s) => {
    const g = s * f.scale * (t.size || 1);
    ctx.font = `${f.weight} ${g}px ${f.family}`;
    const gl = wrap(ctx, t.greeting || '', aw);
    const ms = Math.max(22, s * 0.36) * (t.size || 1);
    ctx.font = `600 ${ms}px ${body}, sans-serif`;
    const ml = t.message ? wrap(ctx, t.message, aw) : [];
    const h = gl.length * g * 1.05 + (ml.length ? ml.length * ms * 1.35 + ms * 0.5 : 0) + (t.from ? ms * 1.9 : 0);
    return { g, gl, ms, ml, h };
  };
  let s = 120 * k / 2, L = fit(s);
  while (L.h > ah && s > 20) { s -= 4; L = fit(s); }
  let y = ay0 + (ah - L.h) / 2;
  ctx.fillStyle = color; ctx.textAlign = 'center'; ctx.textBaseline = 'top';
  const light = /^#(f|e|d)/i.test(color);
  ctx.shadowColor = light ? 'rgba(0,0,0,.35)' : 'rgba(255,255,255,.0)'; ctx.shadowBlur = light ? 8 : 0;
  const cx = ax0 + aw / 2;
  ctx.font = `${f.weight} ${L.g}px ${f.family}`;
  for (const l of L.gl) { ctx.fillText(l, cx, y + L.g * 0.05); y += L.g * 1.05; }
  if (L.ml.length) {
    y += L.ms * 0.5; ctx.font = `600 ${L.ms}px ${body}, sans-serif`;
    for (const l of L.ml) { ctx.fillText(l, cx, y); y += L.ms * 1.35; }
  }
  if (t.from) { y += L.ms * 0.5; ctx.font = `700 ${L.ms * 1.05}px ${body}, sans-serif`; ctx.fillText(t.from, cx, y); }
  ctx.shadowBlur = 0;
}
export const DEFAULTS = {
  christmas: { greeting: 'Merry Christmas', message: 'Wishing you joy, peace and lots of cocoa.', from: 'With love, The Sharma family', font: 'script' },
  birthday: { greeting: 'Happy Birthday!', message: 'Hope your day is full of cake and laughter.', from: 'Love, Riya', font: 'playful' },
  'thank-you': { greeting: 'Thank You!', message: 'You made my day brighter.', from: 'With gratitude, Sam', font: 'playful' },
  'new-year': { greeting: 'Happy New Year 2027', message: 'Here is to new adventures together.', from: 'Cheers, Arjun & Meera', font: 'playful' },
  diwali: { greeting: 'Happy Diwali', message: 'May your home be filled with light and sweets.', from: 'Warm wishes, The Kapoor family', font: 'elegant' },
  congratulations: { greeting: 'Congratulations!', message: 'So proud of everything you have achieved.', from: 'Cheering for you, Neha', font: 'playful' },
  valentine: { greeting: "Happy Valentine's Day", message: 'You are my favourite person.', from: 'Forever yours', font: 'script' },
  anniversary: { greeting: 'Happy Anniversary', message: 'Here is to many more years of love and laughter.', from: 'With love, Priya', font: 'script' },
  'get-well': { greeting: 'Get Well Soon', message: 'Sending sunshine and warm hugs your way.', from: 'Thinking of you, Leo', font: 'playful' },
  'new-baby': { greeting: 'Welcome, Little One', message: 'Congratulations on your beautiful new arrival!', from: 'Love, Aunty Sara', font: 'script' },
  graduation: { greeting: 'Congrats, Graduate!', message: 'The future is yours. So proud of you.', from: 'Love, Mum & Dad', font: 'playful' },
  eid: { greeting: 'Eid Mubarak', message: 'Wishing you peace, joy and blessings.', from: 'Warm wishes, The Khan family', font: 'elegant' },
  holi: { greeting: 'Happy Holi', message: 'May your life be as colorful as this festival.', from: 'Love, Rahul', font: 'playful' },
  rakhi: { greeting: 'Happy Raksha Bandhan', message: 'To the best sibling in the world.', from: 'Love always, Anu', font: 'elegant' },
  'mothers-day': { greeting: "Happy Mother's Day", message: 'Thank you for everything you do. We love you!', from: 'Your kids', font: 'script' },
  'fathers-day': { greeting: "Happy Father's Day", message: 'To the best dad, coach and joke-teller.', from: 'Love, your kids', font: 'playful' },
  easter: { greeting: 'Happy Easter', message: 'Wishing you a sweet and sunny spring.', from: 'Love, Grandma', font: 'playful' },
  halloween: { greeting: 'Happy Halloween', message: 'Have a spook-tacular night!', from: 'Boo! From Max', font: 'playful' },
  thanksgiving: { greeting: 'Happy Thanksgiving', message: 'Grateful for you today and every day.', from: 'With love, The Millers', font: 'elegant' },
  hanukkah: { greeting: 'Happy Hanukkah', message: 'Wishing you eight nights of light and joy.', from: 'Love, Daniel & Leah', font: 'elegant' },
  'lunar-new-year': { greeting: 'Happy Lunar New Year', message: 'Wishing you health, luck and happiness.', from: 'Best wishes, Mei', font: 'elegant' },
  'st-patricks': { greeting: "Happy St. Patrick's Day", message: 'May luck follow you everywhere.', from: 'Cheers, Liam', font: 'playful' },
  'ganesh-chaturthi': { greeting: 'Happy Ganesh Chaturthi', message: 'May Bappa bless your home with joy and success.', from: 'Warm wishes, The Patil family', font: 'elegant' },
  navratri: { greeting: 'Happy Navratri', message: 'Nine nights of colour, music and dance.', from: 'With love, Pooja', font: 'elegant' },
  sankranti: { greeting: 'Happy Makar Sankranti', message: 'May your dreams fly as high as your kites.', from: 'Warm wishes, Rohan', font: 'playful' },
  ramadan: { greeting: 'Ramadan Kareem', message: 'Wishing you a peaceful and blessed month.', from: 'With love, Aisha', font: 'elegant' },
  wedding: { greeting: 'Happily Ever After', message: 'Wishing you a lifetime of love and laughter.', from: 'With love, Priya & Karan', font: 'script' },
  friendship: { greeting: 'Best Friends Forever', message: 'Life is better with you in it.', from: 'Your bestie, Zoe', font: 'playful' },
  'good-luck': { greeting: 'Good Luck!', message: 'You have got this. Go shine!', from: 'Rooting for you, Dev', font: 'playful' },
};
