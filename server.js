'use strict';
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { open } = require('./db');

// ---------- config ----------
const env = process.env;
const cfg = {
  port: Number(env.PORT || 3000),
  dbFile: env.DB_FILE || path.join(__dirname, 'data', 'coolblue.db'),
  mock: env.MOCK_ROBLOX === '1',               // dev mode: no Roblox calls, no payments
  admins: (env.ADMIN_USERS || '').toLowerCase().split(',').map(s => s.trim()).filter(Boolean),
  paymentLink: env.STRIPE_PAYMENT_LINK || '',  // Stripe Payment Link URL
  stripeSecret: env.STRIPE_WEBHOOK_SECRET || '',
  price: env.PRICE_LABEL || '$2.99 one-time',
  discord: env.DISCORD_URL || '',
  minPlaySeconds: Number(env.MIN_PLAY_SECONDS || 180),
};
const RULES = {
  minReviewChars: 40, maxReviewChars: 1000,
  freeDailyReviews: 3, freeGames: 1, paidGames: 3,
  boostCost: 3, boostHours: 24,
  xpReview: 10, xpHelpful: 5, creditReview: 1, creditHelpful: 1,
};

const db = open(cfg.dbFile);
const now = () => Date.now();
const day = (t = now()) => new Date(t).toISOString().slice(0, 10);
const levelOf = xp => Math.floor(Math.sqrt(xp / 50)) + 1;
const nextLevelXp = lvl => lvl * lvl * 50;

// ---------- helpers ----------
class HttpError extends Error { constructor(status, msg) { super(msg); this.status = status; } }
const bad = (msg, status = 400) => { throw new HttpError(status, msg); };

function send(res, status, body, headers = {}) {
  const isJson = typeof body !== 'string' && !Buffer.isBuffer(body);
  res.writeHead(status, { 'Content-Type': isJson ? 'application/json' : 'text/plain', ...headers });
  res.end(isJson ? JSON.stringify(body) : body);
}
function readBody(req, limit = 100_000) {
  return new Promise((resolve, reject) => {
    const chunks = []; let size = 0;
    req.on('data', c => { size += c.length; if (size > limit) { reject(new HttpError(413, 'Too large')); req.destroy(); } else chunks.push(c); });
    req.on('end', () => resolve(Buffer.concat(chunks)));
    req.on('error', reject);
  });
}
function parseCookies(req) {
  const out = {};
  for (const part of (req.headers.cookie || '').split(';')) {
    const i = part.indexOf('=');
    if (i > 0) out[part.slice(0, i).trim()] = decodeURIComponent(part.slice(i + 1).trim());
  }
  return out;
}
const hits = new Map();
function rateLimit(key, max, windowMs) {
  const t = now();
  const arr = (hits.get(key) || []).filter(x => t - x < windowMs);
  if (arr.length >= max) bad('Too many attempts, slow down a bit.', 429);
  arr.push(t); hits.set(key, arr);
}
setInterval(() => { const t = now(); for (const [k, v] of hits) if (!v.some(x => t - x < 3600_000)) hits.delete(k); }, 600_000).unref();

// ---------- Roblox ----------
async function rbx(url, opts) {
  const r = await fetch(url, { ...opts, signal: AbortSignal.timeout(8000), headers: { 'Content-Type': 'application/json', ...(opts && opts.headers) } });
  if (!r.ok) throw new Error('Roblox API ' + r.status);
  return r.json();
}
const roblox = {
  async lookupUser(username) {
    if (cfg.mock) return { id: String(1000 + (parseInt(crypto.createHash('md5').update(username.toLowerCase()).digest('hex').slice(0, 6), 16) % 9_000_000)), name: username };
    const j = await rbx('https://users.roblox.com/v1/usernames/users', { method: 'POST', body: JSON.stringify({ usernames: [username], excludeBannedUsers: true }) });
    const u = j.data && j.data[0];
    return u ? { id: String(u.id), name: u.name } : null;
  },
  async description(id) {
    if (cfg.mock) return null; // mock mode skips the profile check
    return (await rbx('https://users.roblox.com/v1/users/' + id)).description || '';
  },
  async gameInfo(placeId) {
    if (cfg.mock) return { title: 'Mock Game ' + placeId, creatorId: null };
    try {
      const u = await rbx(`https://apis.roblox.com/universes/v1/places/${placeId}/universe`);
      const g = await rbx(`https://games.roblox.com/v1/games?universeIds=${u.universeId}`);
      const d = g.data && g.data[0];
      if (!d) return null;
      return { title: d.name, creatorId: d.creator && d.creator.type === 'User' ? String(d.creator.id) : null };
    } catch { return null; }
  },
};

// ---------- auth ----------
function userFromReq(req) {
  const tok = parseCookies(req).cb_session;
  if (!tok) return null;
  const u = db.prepare('SELECT u.* FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token = ?').get(tok);
  return u && !u.banned ? u : null;
}
const needUser = req => userFromReq(req) || bad('Please log in first.', 401);
const isAdmin = u => cfg.admins.includes(u.username.toLowerCase());
function publicUser(u) {
  const lvl = levelOf(u.xp);
  return {
    id: u.id, username: u.username, robloxId: u.roblox_id, xp: u.xp, credits: u.credits, streak: u.streak,
    paid: !!u.paid, level: lvl, levelFloorXp: (lvl - 1) * (lvl - 1) * 50, nextLevelXp: nextLevelXp(lvl), admin: isAdmin(u),
    reviewsToday: reviewsToday(u.id),
  };
}
const reviewsToday = uid => db.prepare('SELECT COUNT(*) c FROM reviews WHERE reviewer_id = ? AND created_at >= ?').get(uid, new Date(day()).getTime()).c;

// ---------- routes ----------
const routes = [];
const route = (method, pattern, fn) => routes.push({ method, re: new RegExp('^' + pattern.replace(/:(\w+)/g, '(?<$1>[^/]+)') + '$'), fn });

route('GET', '/api/config', async () => ({
  mock: cfg.mock, price: cfg.price, discord: cfg.discord, rules: RULES, minPlaySeconds: cfg.minPlaySeconds,
  canPay: !!cfg.paymentLink || cfg.mock,
}));

route('GET', '/api/me', async ({ req }) => {
  const u = userFromReq(req);
  return { user: u ? publicUser(u) : null };
});

route('POST', '/api/login/start', async ({ body, ip }) => {
  rateLimit('login:' + ip, 15, 600_000);
  const name = String(body.username || '').trim();
  if (!/^[A-Za-z0-9_]{3,20}$/.test(name)) bad('That does not look like a Roblox username.');
  let u;
  try { u = await roblox.lookupUser(name); } catch { bad('Could not reach Roblox right now. Try again in a minute.', 502); }
  if (!u) bad('No Roblox user with that name.', 404);
  const code = 'coolblue-' + crypto.randomBytes(4).toString('hex');
  db.prepare('INSERT OR REPLACE INTO pending_logins (roblox_id, username, code, expires_at) VALUES (?,?,?,?)').run(u.id, u.name, code, now() + 15 * 60_000);
  return { code, username: u.name, skipCheck: cfg.mock };
});

route('POST', '/api/login/verify', async ({ body, ip, res }) => {
  rateLimit('verify:' + ip, 30, 600_000);
  const name = String(body.username || '').trim();
  let ru;
  try { ru = await roblox.lookupUser(name); } catch { bad('Could not reach Roblox right now.', 502); }
  if (!ru) bad('No Roblox user with that name.', 404);
  const p = db.prepare('SELECT * FROM pending_logins WHERE roblox_id = ?').get(ru.id);
  if (!p || p.expires_at < now()) bad('Code expired. Start again.');
  if (!cfg.mock) {
    let desc;
    try { desc = await roblox.description(ru.id); } catch { bad('Could not read your Roblox profile.', 502); }
    if (!desc.includes(p.code)) bad('Code not found in your Roblox "About" section yet. Save your profile and try again.');
  }
  db.prepare('DELETE FROM pending_logins WHERE roblox_id = ?').run(ru.id);
  let u = db.prepare('SELECT * FROM users WHERE roblox_id = ?').get(ru.id);
  if (!u) {
    db.prepare('INSERT INTO users (roblox_id, username, created_at) VALUES (?,?,?)').run(ru.id, ru.name, now());
    u = db.prepare('SELECT * FROM users WHERE roblox_id = ?').get(ru.id);
  } else if (u.username !== ru.name) {
    db.prepare('UPDATE users SET username = ? WHERE id = ?').run(ru.name, u.id);
  }
  if (u.banned) bad('This account is banned.', 403);
  const token = crypto.randomBytes(24).toString('hex');
  db.prepare('INSERT INTO sessions (token, user_id, created_at) VALUES (?,?,?)').run(token, u.id, now());
  res.setHeader('Set-Cookie', `cb_session=${token}; HttpOnly; SameSite=Lax; Path=/; Max-Age=${60 * 60 * 24 * 60}${process.env.NODE_ENV === 'production' ? '; Secure' : ''}`);
  return { ok: true };
});

route('POST', '/api/logout', async ({ req, res }) => {
  const tok = parseCookies(req).cb_session;
  if (tok) db.prepare('DELETE FROM sessions WHERE token = ?').run(tok);
  res.setHeader('Set-Cookie', 'cb_session=; HttpOnly; Path=/; Max-Age=0');
  return { ok: true };
});

const gameOut = g => ({ id: g.id, placeId: g.place_id, title: g.title, description: g.description, reviewCount: g.review_count, boosted: g.boosted_until > now(), owner: g.owner_name, url: 'https://www.roblox.com/games/' + g.place_id });

route('GET', '/api/feed', async ({ req }) => {
  const u = needUser(req);
  const rows = db.prepare(`
    SELECT g.*, o.username owner_name,
      (SELECT started_at FROM play_sessions p WHERE p.user_id = ? AND p.game_id = g.id) started_at
    FROM games g JOIN users o ON o.id = g.owner_id
    WHERE g.active = 1 AND g.owner_id != ?
      AND NOT EXISTS (SELECT 1 FROM reviews r WHERE r.game_id = g.id AND r.reviewer_id = ?)
    ORDER BY (g.boosted_until > ?) DESC, g.review_count ASC, g.created_at DESC LIMIT 40`).all(u.id, u.id, u.id, now());
  return { games: rows.map(g => ({ ...gameOut(g), started: !!g.started_at, remaining: g.started_at ? Math.max(0, Math.ceil((g.started_at + cfg.minPlaySeconds * 1000 - now()) / 1000)) : null })) };
});

route('POST', '/api/games', async ({ req, body }) => {
  const u = needUser(req);
  const limit = u.paid ? RULES.paidGames : RULES.freeGames;
  const count = db.prepare('SELECT COUNT(*) c FROM games WHERE owner_id = ? AND active = 1').get(u.id).c;
  if (count >= limit) bad(u.paid ? `You can list up to ${limit} games.` : `Free members can list ${limit} game. Upgrade to list ${RULES.paidGames}.`, 403);
  const m = String(body.url || '').match(/roblox\.com\/(?:[a-z]{2}\/)?games\/(\d+)/i) || String(body.url || '').match(/^(\d{5,15})$/);
  if (!m) bad('Paste the link of your game, like https://www.roblox.com/games/1234567/My-Game');
  const placeId = m[1];
  const info = await roblox.gameInfo(placeId);
  if (!info) bad('Could not find that game on Roblox. Is it public?');
  if (info.creatorId && info.creatorId !== u.roblox_id) bad('You can only list games created by your own Roblox account.', 403);
  const desc = String(body.description || '').trim().slice(0, 300);
  try {
    db.prepare('INSERT INTO games (owner_id, place_id, title, description, created_at) VALUES (?,?,?,?,?)').run(u.id, placeId, info.title.slice(0, 100), desc, now());
  } catch { bad('You already listed this game.'); }
  return { ok: true };
});

route('GET', '/api/mygames', async ({ req }) => {
  const u = needUser(req);
  const games = db.prepare('SELECT g.*, ? owner_name FROM games g WHERE owner_id = ? AND active = 1 ORDER BY created_at DESC').all(u.username, u.id);
  const revs = db.prepare(`SELECT r.id, r.rating, r.body, r.created_at, r.helpful, u.username reviewer FROM reviews r JOIN users u ON u.id = r.reviewer_id WHERE r.game_id = ? ORDER BY r.created_at DESC`);
  return { games: games.map(g => ({ ...gameOut(g), reviews: revs.all(g.id) })) };
});

route('POST', '/api/games/:id/remove', async ({ req, params }) => {
  const u = needUser(req);
  const r = db.prepare('UPDATE games SET active = 0 WHERE id = ? AND owner_id = ?').run(params.id, u.id);
  if (!r.changes) bad('Game not found.', 404);
  return { ok: true };
});

route('POST', '/api/games/:id/boost', async ({ req, params }) => {
  const u = needUser(req);
  const g = db.prepare('SELECT * FROM games WHERE id = ? AND owner_id = ? AND active = 1').get(params.id, u.id) || bad('Game not found.', 404);
  if (u.credits < RULES.boostCost) bad(`A boost costs ${RULES.boostCost} credits. Review other games to earn more.`, 403);
  const until = Math.max(now(), g.boosted_until) + RULES.boostHours * 3600_000;
  db.prepare('UPDATE users SET credits = credits - ? WHERE id = ?').run(RULES.boostCost, u.id);
  db.prepare('UPDATE games SET boosted_until = ? WHERE id = ?').run(until, g.id);
  return { ok: true };
});

route('POST', '/api/games/:id/start', async ({ req, params }) => {
  const u = needUser(req);
  const g = db.prepare('SELECT * FROM games WHERE id = ? AND active = 1').get(params.id) || bad('Game not found.', 404);
  if (g.owner_id === u.id) bad('You cannot review your own game.');
  db.prepare('INSERT OR IGNORE INTO play_sessions (user_id, game_id, started_at) VALUES (?,?,?)').run(u.id, g.id, now());
  const ps = db.prepare('SELECT started_at FROM play_sessions WHERE user_id = ? AND game_id = ?').get(u.id, g.id);
  return { remaining: Math.max(0, Math.ceil((ps.started_at + cfg.minPlaySeconds * 1000 - now()) / 1000)) };
});

route('POST', '/api/games/:id/review', async ({ req, params, body }) => {
  const u = needUser(req);
  const g = db.prepare('SELECT * FROM games WHERE id = ? AND active = 1').get(params.id) || bad('Game not found.', 404);
  if (g.owner_id === u.id) bad('You cannot review your own game.');
  const ps = db.prepare('SELECT started_at FROM play_sessions WHERE user_id = ? AND game_id = ?').get(u.id, g.id);
  if (!ps) bad('Press "Play" first and actually try the game.');
  const wait = ps.started_at + cfg.minPlaySeconds * 1000 - now();
  if (wait > 0) bad(`Play at least ${Math.round(cfg.minPlaySeconds / 60)} minutes first. ${Math.ceil(wait / 1000)}s to go.`);
  const text = String(body.body || '').trim();
  const rating = Number(body.rating);
  if (!Number.isInteger(rating) || rating < 1 || rating > 5) bad('Pick a rating from 1 to 5.');
  if (text.length < RULES.minReviewChars) bad(`Write at least ${RULES.minReviewChars} characters of useful feedback.`);
  if (text.length > RULES.maxReviewChars) bad('That review is too long.');
  if (!u.paid && reviewsToday(u.id) >= RULES.freeDailyReviews) bad(`Free members can review ${RULES.freeDailyReviews} games per day. Upgrade for unlimited.`, 403);

  const today = day(), yesterday = day(now() - 86400_000);
  let streak = u.streak, xp = RULES.xpReview;
  if (u.last_review_day !== today) {
    streak = u.last_review_day === yesterday ? u.streak + 1 : 1;
    xp += Math.min(streak, 7) * 2; // daily streak bonus
  }
  try {
    db.prepare('INSERT INTO reviews (game_id, reviewer_id, rating, body, created_at) VALUES (?,?,?,?,?)').run(g.id, u.id, rating, text, now());
  } catch { bad('You already reviewed this game.'); }
  db.prepare('UPDATE games SET review_count = review_count + 1 WHERE id = ?').run(g.id);
  db.prepare('UPDATE users SET xp = xp + ?, credits = credits + ?, streak = ?, last_review_day = ? WHERE id = ?').run(xp, RULES.creditReview, streak, today, u.id);
  return { xp, credits: RULES.creditReview, streak };
});

route('POST', '/api/reviews/:id/helpful', async ({ req, params }) => {
  const u = needUser(req);
  const r = db.prepare('SELECT r.*, g.owner_id FROM reviews r JOIN games g ON g.id = r.game_id WHERE r.id = ?').get(params.id) || bad('Review not found.', 404);
  if (r.owner_id !== u.id) bad('Only the game owner can do this.', 403);
  if (r.helpful) bad('Already marked helpful.');
  db.prepare('UPDATE reviews SET helpful = 1 WHERE id = ?').run(r.id);
  db.prepare('UPDATE users SET xp = xp + ?, credits = credits + ? WHERE id = ?').run(RULES.xpHelpful, RULES.creditHelpful, r.reviewer_id);
  return { ok: true };
});

route('POST', '/api/reviews/:id/report', async ({ req, params }) => {
  const u = needUser(req);
  const r = db.prepare('SELECT r.*, g.owner_id FROM reviews r JOIN games g ON g.id = r.game_id WHERE r.id = ?').get(params.id) || bad('Review not found.', 404);
  if (r.owner_id !== u.id) bad('Only the game owner can report a review.', 403);
  db.prepare('UPDATE reviews SET reported = 1 WHERE id = ?').run(r.id);
  return { ok: true };
});

route('GET', '/api/leaderboard', async ({ req }) => {
  needUser(req);
  const top = db.prepare('SELECT username, xp, streak, paid FROM users WHERE banned = 0 AND xp > 0 ORDER BY xp DESC LIMIT 20').all()
    .map(x => ({ username: x.username, xp: x.xp, level: levelOf(x.xp), streak: x.streak, paid: !!x.paid }));
  const weekAgo = now() - 7 * 86400_000;
  const weekly = db.prepare(`SELECT u.username, COUNT(*) reviews FROM reviews r JOIN users u ON u.id = r.reviewer_id
    WHERE r.created_at >= ? AND u.banned = 0 GROUP BY u.id ORDER BY reviews DESC LIMIT 10`).all(weekAgo);
  return { top, weekly };
});

// payments
function grantPaid(userId, ref, cents) {
  try { db.prepare('INSERT INTO payments (user_id, provider_ref, amount_cents, created_at) VALUES (?,?,?,?)').run(userId, ref, cents, now()); } catch { return; }
  db.prepare('UPDATE users SET paid = 1, credits = credits + 5 WHERE id = ?').run(userId);
}
route('GET', '/api/upgrade-link', async ({ req }) => {
  const u = needUser(req);
  if (!cfg.paymentLink) return { url: null };
  const url = new URL(cfg.paymentLink);
  url.searchParams.set('client_reference_id', String(u.id));
  return { url: url.toString() };
});
route('POST', '/api/dev/upgrade', async ({ req }) => {
  if (!cfg.mock) bad('Not available.', 404);
  grantPaid(needUser(req).id, 'dev-' + crypto.randomUUID(), 0);
  return { ok: true };
});

function verifyStripe(raw, header, secret) {
  const parts = Object.fromEntries(String(header || '').split(',').map(p => p.split('=')));
  if (!parts.t || !parts.v1) return false;
  if (Math.abs(Date.now() / 1000 - Number(parts.t)) > 600) return false;
  const exp = crypto.createHmac('sha256', secret).update(parts.t + '.' + raw).digest('hex');
  const a = Buffer.from(exp), b = Buffer.from(parts.v1);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

// admin
const needAdmin = req => { const u = needUser(req); if (!isAdmin(u)) bad('Admins only.', 403); return u; };
route('GET', '/api/admin/overview', async ({ req }) => {
  needAdmin(req);
  const c = t => db.prepare(`SELECT COUNT(*) c FROM ${t}`).get().c;
  return {
    users: c('users'), paid: db.prepare('SELECT COUNT(*) c FROM users WHERE paid = 1').get().c, games: c('games'), reviews: c('reviews'),
    revenueCents: db.prepare('SELECT COALESCE(SUM(amount_cents),0) s FROM payments').get().s,
    reported: db.prepare(`SELECT r.id, r.body, u.username reviewer FROM reviews r JOIN users u ON u.id = r.reviewer_id WHERE r.reported = 1 ORDER BY r.created_at DESC LIMIT 50`).all(),
  };
});
route('POST', '/api/admin/ban', async ({ req, body }) => {
  needAdmin(req);
  const r = db.prepare('UPDATE users SET banned = 1 WHERE username = ? COLLATE NOCASE').run(String(body.username || ''));
  if (!r.changes) bad('User not found.', 404);
  return { ok: true };
});
route('POST', '/api/admin/grant', async ({ req, body }) => {
  needAdmin(req);
  const u = db.prepare('SELECT id FROM users WHERE username = ? COLLATE NOCASE').get(String(body.username || '')) || bad('User not found.', 404);
  grantPaid(u.id, 'manual-' + crypto.randomUUID(), 0);
  return { ok: true };
});
route('POST', '/api/admin/delete-review', async ({ req, body }) => {
  needAdmin(req);
  const r = db.prepare('SELECT * FROM reviews WHERE id = ?').get(Number(body.id)) || bad('Review not found.', 404);
  db.prepare('DELETE FROM reviews WHERE id = ?').run(r.id);
  db.prepare('UPDATE games SET review_count = MAX(review_count - 1, 0) WHERE id = ?').run(r.game_id);
  return { ok: true };
});

// ---------- static ----------
const PUB = path.join(__dirname, 'public');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.ico': 'image/x-icon' };
function serveStatic(req, res, pathname) {
  let rel = pathname === '/' ? '/index.html' : pathname;
  const file = path.normalize(path.join(PUB, rel));
  if (!file.startsWith(PUB + path.sep)) return send(res, 403, 'Forbidden');
  fs.readFile(file, (err, data) => {
    if (err) return send(res, 404, 'Not found');
    res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream', 'Cache-Control': 'no-cache' });
    res.end(data);
  });
}

// ---------- server ----------
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('Referrer-Policy', 'same-origin');
  try {
    if (!url.pathname.startsWith('/api/')) return serveStatic(req, res, url.pathname);
    const ip = (req.headers['x-forwarded-for'] || req.socket.remoteAddress || '').split(',')[0].trim();

    if (req.method === 'POST' && url.pathname === '/api/stripe-webhook') {
      const raw = (await readBody(req, 1_000_000)).toString();
      if (!cfg.stripeSecret || !verifyStripe(raw, req.headers['stripe-signature'], cfg.stripeSecret)) return send(res, 400, { error: 'bad signature' });
      const ev = JSON.parse(raw);
      if (ev.type === 'checkout.session.completed') {
        const s = ev.data.object;
        const uid = Number(s.client_reference_id);
        if (uid && s.payment_status === 'paid') grantPaid(uid, s.id, s.amount_total || 0);
      }
      return send(res, 200, { received: true });
    }

    for (const r of routes) {
      if (r.method !== req.method) continue;
      const m = url.pathname.match(r.re);
      if (!m) continue;
      let body = {};
      if (req.method === 'POST') {
        if (!(req.headers['content-type'] || '').includes('application/json')) bad('Content-Type must be application/json', 415);
        const raw = await readBody(req);
        try { body = raw.length ? JSON.parse(raw) : {}; } catch { bad('Invalid JSON'); }
      }
      const out = await r.fn({ req, res, body, params: m.groups || {}, ip });
      return send(res, 200, out);
    }
    send(res, 404, { error: 'Not found' });
  } catch (e) {
    if (e instanceof HttpError) return send(res, e.status, { error: e.message });
    console.error(e);
    send(res, 500, { error: 'Something went wrong.' });
  }
});

if (require.main === module) {
  server.listen(cfg.port, () => console.log(`Cool Blue running on http://localhost:${cfg.port}${cfg.mock ? '  (MOCK mode)' : ''}`));
}
module.exports = { server, cfg, db };
