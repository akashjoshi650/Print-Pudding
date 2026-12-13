// AD SLOT: after AdSense approval, replace the inner span with your ad unit.
export default function Ad({ kind = 'wide' }) {
  return <div className={`ad ${kind}`} aria-label="Advertisement"><span>Advertisement</span></div>;
}
