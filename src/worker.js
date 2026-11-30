// Airheads Lite website Worker.
// Pages, images and fonts are served straight from ./public by Cloudflare.
// This script only handles what a static file cannot: account deletion requests and the /get link.

const LIVE_HOST = 'lite.airheads.app';
// Set to true on launch day. Until then every address is kept out of search engines.
const LAUNCHED = false;

// Store pages. Fill these in once each listing is live; until then /get opens the home page.
const APP_STORE_URL = '';
const GOOGLE_PLAY_URL = '';

const REQUESTS_TO = 'hello@airheads.app';
const REQUESTS_FROM = 'lite@airheads.app';

const json = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const clean = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);

async function deleteRequest(request, env) {
  if (request.method !== 'POST') return json({ ok: false }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ ok: false }, 400); }
  // A hidden field people never see. Anything typed in it came from a bot: say thanks and drop it.
  if (clean(data.website, 200)) return json({ ok: true });
  const email = clean(data.email, 200);
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json({ ok: false, error: 'Please give a valid email address.' }, 400);
  const received = new Date().toISOString();
  const lines = [
    'Someone has asked for an Airheads Lite account to be deleted, using the form on lite.airheads.app/delete-account.',
    '',
    `Email address given: ${email}`,
    `Received: ${received}`,
    '',
    'Before deleting anything, email that address to check the request came from its owner.',
    'Reply within one month (the page promises this).',
  ];
  const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  try {
    await env.EMAIL.send({
      from: REQUESTS_FROM,
      to: REQUESTS_TO,
      subject: `AIRHEADS LITE — ACCOUNT DELETION REQUEST — ${email}`,
      text: lines.join('\n'),
      html: `<p>${lines.map(esc).join('<br>')}</p>`,
    });
  } catch (err) {
    console.error('Deletion request email failed', err && err.code, err && err.message);
    return json({ ok: false }, 502);
  }
  return json({ ok: true });
}

// /get: the address on the QR code and in posts. Sends phones to their own store.
function getApp(request, url) {
  const ua = request.headers.get('user-agent') || '';
  let to = '';
  if (/iPhone|iPad|iPod/i.test(ua) || (/Macintosh/i.test(ua) && /Mobile/i.test(ua))) to = APP_STORE_URL;
  else if (/Android/i.test(ua)) to = GOOGLE_PLAY_URL;
  if (!to) to = new URL('/#pricing', url).toString();
  return new Response(null, { status: 302, headers: { location: to, 'cache-control': 'no-store' } });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === `www.${LIVE_HOST}`) { url.hostname = LIVE_HOST; return Response.redirect(url.toString(), 301); }
    if (url.pathname === '/api/delete-request') return deleteRequest(request, env);
    if (url.pathname === '/get' || url.pathname === '/get/') return getApp(request, url);
    const page = await env.ASSETS.fetch(request);
    if (LAUNCHED && url.hostname === LIVE_HOST) return page;
    // Before launch, and always on the workers.dev preview address, search engines are told to stay away.
    const preview = new Response(page.body, page);
    preview.headers.set('X-Robots-Tag', 'noindex, nofollow');
    return preview;
  },
};
