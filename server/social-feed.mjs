/* Optional server-side feed (Option B). Deploy as a serverless function (Cloudflare Workers,
   Vercel, Netlify or similar) and put its URL in js/config.js > feedEndpoint.
   Secrets live only in the host's environment variables:
     META_API_VERSION, FB_PAGE_ID, FB_PAGE_TOKEN, IG_USER_ID, IG_TOKEN, ALLOWED_ORIGIN
   Requires Meta app setup and the relevant permissions. X and LinkedIn need their own
   paid or approved API access; add an adapter below once granted. Check current platform terms.
   UNTESTED against live accounts: verify after credentials exist. */
let cache = { at: 0, items: [] };
const TTL = 15 * 60 * 1000; // respect rate limits
const day = (d) => new Date(d).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
const item = (source, text, url, date) => ({
  source, url, date, when: day(date),
  title: (text || 'New post').split('\n')[0].slice(0, 110),
  summary: (text || '').slice(0, 220)
});
async function graph(env, path, token) {
  const r = await fetch(`https://graph.facebook.com/${env.META_API_VERSION}/${path}`,
    { headers: { Authorization: `Bearer ${token}` } });
  if (!r.ok) throw new Error(`Meta API ${r.status}`);
  return (await r.json()).data || [];
}
const adapters = [
  async (env) => env.FB_PAGE_TOKEN ? (await graph(env, `${env.FB_PAGE_ID}/posts?fields=message,permalink_url,created_time&limit=6`, env.FB_PAGE_TOKEN))
    .map((p) => item('Facebook', p.message, p.permalink_url, p.created_time)) : [],
  async (env) => env.IG_TOKEN ? (await graph(env, `${env.IG_USER_ID}/media?fields=caption,permalink,timestamp&limit=6`, env.IG_TOKEN))
    .map((p) => item('Instagram', p.caption, p.permalink, p.timestamp)) : []
];
export default {
  async fetch(request, env) {
    if (Date.now() - cache.at > TTL) {
      const results = await Promise.allSettled(adapters.map((a) => a(env)));
      const items = results.flatMap((r) => (r.status === 'fulfilled' ? r.value : []))
        .sort((a, b) => new Date(b.date) - new Date(a.date)).slice(0, 12);
      cache = { at: Date.now(), items: items.length ? items : cache.items };
    }
    return new Response(JSON.stringify(cache.items), { headers: {
      'Content-Type': 'application/json',
      'Cache-Control': 'public, max-age=900',
      'Access-Control-Allow-Origin': env.ALLOWED_ORIGIN || 'null'
    } });
  }
};
