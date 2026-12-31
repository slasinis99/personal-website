// Serves the static site and fills in current ratings from lasinisanalytics.com.
// If that site can't be read, visitors see the last copy saved by build.py.
const LA = 'https://lasinisanalytics.com';
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const text = s => s.replace(/<[^>]+>/g, '').replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
  .replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();

export function parse(page, now = new Date()) {
  const table = page.match(/<table[^>]*ratings-data-table[\s\S]*?<\/table>/)?.[0] ?? '';
  const teams = [...table.matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<td[^>]*>([\s\S]*?)<\/td>/g)].map(c => text(c[1])))
    .filter(r => r.length >= 5 && Number.isFinite(+r[2])).slice(0, 8);
  if (teams.length < 8) throw new Error('ratings table not found');
  const top = Math.max(...teams.map(t => +t[2]));
  const bars = teams.map(([rank, team, net]) => `<li><span>${esc(rank)}</span><b>${esc(team)}</b><i><u style="width:${(Math.max(+net, 0) / top * 100).toFixed(1)}%"></u></i><em>${+net < 0 ? '' : '+'}${(+net).toFixed(1)}</em></li>`).join('');
  // The home page lists each game as <a href="/games/ID" data-away-team data-home-team>, best matchup first.
  const day = text(page.match(/data-upcoming-section[\s\S]*?<span class="muted tiny">([\s\S]*?)<\/span>/)?.[1] ?? '').match(/[A-Z][a-z]{2} \d{1,2}\b/)?.[0];
  const games = [...page.matchAll(/<a\b([^>]*href="\/games\/(\d+)"[^>]*data-live-context="home"[^>]*)>([\s\S]*?)<\/a>/g)].slice(0, 5).map(([, attrs, id, body]) => {
    const [away, home] = ['away', 'home'].map(k => text(attrs.match(new RegExp(`data-${k}-team="([^"]*)"`))?.[1] ?? ''));
    if (!away || !home) return '';
    const names = [...body.matchAll(/<strong>([\s\S]*?)<\/strong>/g)].map(m => m[1]);
    const rank = i => { const r = text(names[i]?.match(/ap-rank">([\s\S]*?)<\/span>/)?.[1] ?? '').replace('#', ''); return r ? `#${r} ` : ''; };
    const [time, tv] = [...body.matchAll(/<span>([^<]*)<\/span>/g)].map(m => text(m[1]));
    const live = /class="live-now"(?![^>]*\bhidden\b)[^>]*>/.test(body);
    const when = [...(live ? ['Live now'] : [day, time]), tv].filter(Boolean).join(', ');
    return `<li><a href="${LA}/games/${id}"><b>${esc(`${rank(0)}${away} at ${rank(1)}${home}`)}</b><span>${esc(when)}</span></a></li>`;
  }).join('') || (page.includes('data-upcoming-section') ? `<li><a href="${LA}/games"><b>See the latest games on Lasinis Analytics</b></a></li>` : '<li>No upcoming games are listed right now.</li>');
  const stamp = now.toLocaleString('en-US', { timeZone: 'America/Chicago', dateStyle: 'long', timeStyle: 'short' }) + ' CT';
  return { bars, games, stamp };
}

export default {
  async fetch(request, env, ctx) {
    const res = await env.ASSETS.fetch(request);
    if (request.method !== 'GET' || res.status !== 200) return res;
    try {
      const cache = caches.default, key = new Request(LA + '/__personal-site-cache');
      let hit = await cache.match(key), data;
      if (hit) data = await hit.json();
      else {
        const r = await fetch(LA + '/', { headers: { 'user-agent': 'personal-site-refresh' }, signal: AbortSignal.timeout(4000) });
        if (!r.ok) throw new Error('status ' + r.status);
        data = parse(await r.text());
        ctx.waitUntil(cache.put(key, new Response(JSON.stringify(data), { headers: { 'cache-control': 'max-age=300' } })));
      }
      const put = html => ({ element: e => { e.setInnerContent(html, { html: true }); } });
      const out = new HTMLRewriter().on('#bars', put(data.bars)).on('#games', put(data.games)).on('#stamp', put(data.stamp)).transform(res);
      const h = new Headers(out.headers); h.set('cache-control', 'public, max-age=60'); h.delete('etag');
      return new Response(out.body, { status: 200, headers: h });
    } catch (e) { console.log('using saved ratings:', e.message); return res; }
  },
};
