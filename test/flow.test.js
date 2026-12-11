'use strict';
process.env.MOCK_ROBLOX = '1';
process.env.DB_FILE = ':memory:';
process.env.MIN_PLAY_SECONDS = '1';
process.env.ADMIN_USERS = 'alice';
process.env.STRIPE_WEBHOOK_SECRET = 'whsec_test';
const test = require('node:test');
const assert = require('node:assert');
const crypto = require('node:crypto');
const { server } = require('../server');

let base;
test.before(async () => { await new Promise(r => server.listen(0, r)); base = 'http://localhost:' + server.address().port; });
test.after(() => server.close());

async function call(path, body, cookie) {
  const r = await fetch(base + path, { method: body === undefined ? 'GET' : 'POST', headers: { 'Content-Type': 'application/json', ...(cookie ? { cookie } : {}) }, body: body === undefined ? undefined : JSON.stringify(body) });
  return { status: r.status, json: await r.json().catch(() => ({})), cookie: (r.headers.get('set-cookie') || '').split(';')[0] };
}
async function login(name) {
  await call('/api/login/start', { username: name });
  const r = await call('/api/login/verify', { username: name });
  assert.equal(r.status, 200);
  return r.cookie;
}
const sleep = ms => new Promise(r => setTimeout(r, ms));

test('full flow: list, play, review, helpful, boost, pro', async () => {
  const alice = await login('alice'), bob = await login('bobby');
  assert.equal((await call('/api/feed')).status, 401);

  assert.equal((await call('/api/games', { url: 'https://www.roblox.com/games/111/Cool', description: 'hi' }, alice)).status, 200);
  assert.equal((await call('/api/games', { url: 'https://www.roblox.com/games/222/Two' }, alice)).status, 403, 'free limit 1 game');

  let feed = (await call('/api/feed', undefined, bob)).json.games;
  assert.equal(feed.length, 1);
  const gid = feed[0].id;
  assert.equal((await call('/api/feed', undefined, alice)).json.games.length, 0, 'own game hidden');

  const long = 'The first minute was confusing but the obby jumps felt great.';
  assert.equal((await call(`/api/games/${gid}/review`, { rating: 4, body: long }, bob)).status, 400, 'must press play first');
  await call(`/api/games/${gid}/start`, {}, bob);
  assert.equal((await call(`/api/games/${gid}/review`, { rating: 4, body: long }, bob)).status, 400, 'timer not elapsed');
  await sleep(1100);
  assert.equal((await call(`/api/games/${gid}/review`, { rating: 4, body: 'too short' }, bob)).status, 400);
  const ok = await call(`/api/games/${gid}/review`, { rating: 4, body: long }, bob);
  assert.equal(ok.status, 200);
  assert.equal(ok.json.xp, 12); // 10 + streak 1 * 2
  assert.equal((await call(`/api/games/${gid}/review`, { rating: 4, body: long }, bob)).status, 400, 'no double review');

  const mine = (await call('/api/mygames', undefined, alice)).json.games[0];
  assert.equal(mine.reviews.length, 1);
  assert.equal((await call(`/api/reviews/${mine.reviews[0].id}/helpful`, {}, bob)).status, 403, 'only owner');
  assert.equal((await call(`/api/reviews/${mine.reviews[0].id}/helpful`, {}, alice)).status, 200);
  const bobMe = (await call('/api/me', undefined, bob)).json.user;
  assert.equal(bobMe.xp, 17); assert.equal(bobMe.credits, 2);

  assert.equal((await call(`/api/games/${gid}/boost`, {}, alice)).status, 403, 'alice has no credits');
  assert.equal((await call('/api/dev/upgrade', {}, alice)).status, 200);
  assert.equal((await call('/api/games', { url: '2222222' }, alice)).status, 200, 'pro lists more');
});

test('stripe webhook verifies signature and grants pro', async () => {
  const carol = await login('carol');
  const id = (await call('/api/me', undefined, carol)).json.user.id;
  const raw = JSON.stringify({ type: 'checkout.session.completed', data: { object: { id: 'cs_1', client_reference_id: String(id), payment_status: 'paid', amount_total: 299 } } });
  const t = Math.floor(Date.now() / 1000);
  const sig = crypto.createHmac('sha256', 'whsec_test').update(t + '.' + raw).digest('hex');
  const bad = await fetch(base + '/api/stripe-webhook', { method: 'POST', headers: { 'stripe-signature': `t=${t},v1=deadbeef` }, body: raw });
  assert.equal(bad.status, 400);
  const good = await fetch(base + '/api/stripe-webhook', { method: 'POST', headers: { 'stripe-signature': `t=${t},v1=${sig}` }, body: raw });
  assert.equal(good.status, 200);
  assert.equal((await call('/api/me', undefined, carol)).json.user.paid, true);
});

test('admin only, static files, no path traversal', async () => {
  const bob = await login('bobby');
  assert.equal((await call('/api/admin/overview', undefined, bob)).status, 403);
  const alice = await login('alice');
  assert.equal((await call('/api/admin/overview', undefined, alice)).status, 200);
  assert.equal((await fetch(base + '/')).status, 200);
  assert.equal((await fetch(base + '/app.js')).status, 200);
  assert.notEqual((await fetch(base + '/..%2fserver.js')).status, 200);
});
