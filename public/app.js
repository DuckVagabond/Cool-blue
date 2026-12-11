'use strict';
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
let me = null, cfg = null, timer = null;

async function api(path, body) {
  const r = await fetch('/api' + path, body === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) { const e = new Error(j.error || 'Error'); e.status = r.status; throw e; }
  return j;
}
function toast(msg, isBad) {
  const t = $('#toast'); t.textContent = msg; t.className = 'show' + (isBad ? ' bad' : '');
  clearTimeout(toast.t); toast.t = setTimeout(() => t.className = '', 3500);
}
const act = fn => async (...a) => { try { await fn(...a); } catch (e) { toast(e.message, true); if (e.status === 401) { me = null; location.hash = '#/login'; } } };
const stars = n => '★'.repeat(n) + '☆'.repeat(5 - n);

function nav() {
  const h = location.hash || '#/';
  const tab = (href, label) => `<a class="tab ${h === href ? 'on' : ''}" href="${href}">${label}</a>`;
  $('#top').innerHTML = `<div class="nav"><a class="logo" href="#/">🧊 Cool Blue</a>` + (me ? `
    ${tab('#/discover', 'Play & Review')}${tab('#/mine', 'My Games')}${tab('#/leaderboard', 'Leaderboard')}${tab('#/me', 'Profile')}
    <span class="pill">Lv ${me.level}</span><span class="pill gold">🪙 ${me.credits}</span><span class="pill">🔥 ${me.streak}</span>` : `<a class="btn sm" href="#/login">Log in</a>`) + `</div>`;
}

const views = {
  async home() {
    $('#app').innerHTML = `
    <section class="hero">
      <h1>Get real players for your Roblox game.<br>Be a real player for others.</h1>
      <p>Cool Blue is a playtest exchange. Play other creators' games, leave honest feedback, earn XP and credits, then spend them to get your own game in front of more people.</p>
      <a class="btn" href="#/${me ? 'discover' : 'login'}">${me ? 'Go play & review' : 'Join with your Roblox name'}</a>
      ${cfg.discord ? `<a class="btn ghost" href="${esc(cfg.discord)}" target="_blank" rel="noopener">Join the Discord</a>` : ''}
    </section>
    <div class="steps">
      <div class="card step"><b>1️⃣</b><b style="font-size:18px">List your game</b><span class="mut">Paste your Roblox game link. It takes 10 seconds.</span></div>
      <div class="card step"><b>2️⃣</b><b style="font-size:18px">Play &amp; review</b><span class="mut">Play another game for ${Math.round(cfg.minPlaySeconds / 60)} minutes, then write useful feedback.</span></div>
      <div class="card step"><b>3️⃣</b><b style="font-size:18px">Earn &amp; level up</b><span class="mut">XP, streaks and credits. Spend credits to boost your game to the top.</span></div>
    </div>
    <div class="card"><b>Why feedback instead of follow-for-follow?</b><p class="mut">Empty follows don't make a game grow. Roblox rewards games that players stay in and come back to. Real playtests and honest feedback make your game better, and that's what actually brings players.</p></div>`;
  },

  async login() {
    if (me) return (location.hash = '#/discover');
    const el = $('#app');
    el.innerHTML = `<div class="card" style="max-width:480px;margin:30px auto"><h2 style="margin-top:0">Log in with Roblox</h2>
      <p class="mut">No password. We just check that you own the account by looking for a short code in your Roblox profile.</p>
      <label>Your Roblox username</label><input id="u" autocomplete="off" placeholder="e.g. Builderman">
      <p><button class="btn" id="go">Continue</button></p><div id="step2"></div></div>`;
    $('#go').onclick = act(async () => {
      const r = await api('/login/start', { username: $('#u').value });
      $('#step2').innerHTML = r.skipCheck ? `<p class="mut">Dev mode: no profile check.</p><button class="btn" id="ok">Log in as ${esc(r.username)}</button>` : `
        <p><b>1.</b> Open your Roblox profile and paste this code anywhere in your <b>About</b> section, then save:</p>
        <p><code class="code">${esc(r.code)}</code></p>
        <p><b>2.</b> Come back and press the button. You can remove the code afterwards.</p><button class="btn" id="ok">I added it, verify me</button>`;
      $('#ok').onclick = act(async () => {
        await api('/login/verify', { username: r.username });
        me = (await api('/me')).user; nav(); location.hash = '#/discover'; toast('Welcome, ' + me.username + '!');
      });
    });
  },

  async discover() {
    const { games } = await api('/feed');
    $('#app').innerHTML = `<h1>Play &amp; Review</h1>
      <p class="mut">Pick a game, play it for ${Math.round(cfg.minPlaySeconds / 60)} minutes, then come back and write honest, useful feedback. +${cfg.rules.xpReview} XP and +${cfg.rules.creditReview} 🪙 each.
      ${me.paid ? '' : `Free: ${me.reviewsToday}/${cfg.rules.freeDailyReviews} reviews today.`}</p>
      ${games.length ? `<div class="grid">${games.map(g => `<div class="card" id="g${g.id}">
        <div class="row sp"><b>${esc(g.title)}</b>${g.boosted ? '<span class="badge boost">Boosted</span>' : ''}</div>
        <div class="mut" style="font-size:13px">by ${esc(g.owner)} · ${g.reviewCount} review${g.reviewCount === 1 ? '' : 's'}</div>
        ${g.description ? `<p style="margin:8px 0">${esc(g.description)}</p>` : ''}
        <div class="row"><button class="btn sm" data-play="${g.id}" data-url="${esc(g.url)}">${g.started ? 'Continue' : '▶ Play'}</button></div></div>`).join('')}</div>`
        : `<div class="card">Nothing to review right now. You've seen everything! Invite friends or check back soon.</div>`}`;
    document.querySelectorAll('[data-play]').forEach(b => b.onclick = act(async () => {
      const id = b.dataset.play; window.open(b.dataset.url, '_blank', 'noopener');
      const r = await api(`/games/${id}/start`, {});
      reviewForm(games.find(x => x.id == id), r.remaining);
    }));
    const pending = games.find(g => g.started);
    if (pending) { /* resume timers by clicking Continue */ }
  },

  async mine() {
    const { games } = await api('/mygames');
    const limit = me.paid ? cfg.rules.paidGames : cfg.rules.freeGames;
    $('#app').innerHTML = `<h1>My Games</h1>
      ${games.length < limit ? `<div class="card"><b>List a game</b>
        <label>Roblox game link</label><input id="url" placeholder="https://www.roblox.com/games/1234567/My-Game">
        <label>What should testers look at? (optional)</label><input id="desc" maxlength="300" placeholder="e.g. Is the first 2 minutes clear? Does the obby feel fair?">
        <p><button class="btn" id="add">Add game</button></p></div>` : `<p class="mut">You've reached your limit of ${limit} game${limit > 1 ? 's' : ''}. ${me.paid ? '' : '<a href="#/me">Upgrade</a> to list more.'}</p>`}
      ${games.map(g => `<div class="card"><div class="row sp"><div><b>${esc(g.title)}</b> ${g.boosted ? '<span class="badge boost">Boosted</span>' : ''}<div class="mut" style="font-size:13px">${g.reviewCount} review${g.reviewCount === 1 ? '' : 's'} · <a href="${esc(g.url)}" target="_blank" rel="noopener">open on Roblox</a></div></div>
        <div class="row"><button class="btn sm gold" data-boost="${g.id}">🚀 Boost 24h (${cfg.rules.boostCost} 🪙)</button><button class="btn sm ghost" data-rm="${g.id}">Remove</button></div></div>
        ${g.reviews.map(r => `<div class="review"><div class="row sp"><span><span class="stars">${stars(r.rating)}</span> <b>${esc(r.reviewer)}</b></span>
          <span>${r.helpful ? '<span class="badge">Helpful</span>' : `<button class="btn sm ghost" data-help="${r.id}">👍 Helpful</button>`} <button class="btn sm ghost" data-rep="${r.id}">Report</button></span></div>
          <p style="margin:6px 0 0">${esc(r.body)}</p></div>`).join('') || '<p class="mut" style="margin:10px 0 0">No reviews yet. Boost your game or review others to climb the feed.</p>'}</div>`).join('')}`;
    const add = $('#add'); if (add) add.onclick = act(async () => { await api('/games', { url: $('#url').value, description: $('#desc').value }); toast('Game added!'); views.mine(); });
    const bind = (attr, path, msg, after) => document.querySelectorAll(`[data-${attr}]`).forEach(b => b.onclick = act(async () => { await api(path(b.dataset[attr]), {}); toast(msg); await refreshMe(); after ? after() : views.mine(); }));
    bind('boost', id => `/games/${id}/boost`, 'Boosted for 24h 🚀');
    bind('rm', id => `/games/${id}/remove`, 'Removed');
    bind('help', id => `/reviews/${id}/helpful`, 'Marked helpful. The reviewer got a bonus!');
    bind('rep', id => `/reviews/${id}/report`, 'Reported. Thanks.');
  },

  async leaderboard() {
    const { top, weekly } = await api('/leaderboard');
    $('#app').innerHTML = `<h1>Leaderboard</h1><div class="grid">
      <div class="card"><b>Top XP</b><table>${top.map((u, i) => `<tr><td>${i + 1}</td><td>${esc(u.username)} ${u.paid ? '<span class="badge">Pro</span>' : ''}</td><td>Lv ${u.level}</td><td>${u.xp} XP</td></tr>`).join('') || '<tr><td>Nobody yet. Be first!</td></tr>'}</table></div>
      <div class="card"><b>Most reviews this week</b><table>${weekly.map((u, i) => `<tr><td>${i + 1}</td><td>${esc(u.username)}</td><td>${u.reviews}</td></tr>`).join('') || '<tr><td>No reviews yet this week.</td></tr>'}</table></div></div>`;
  },

  async me() {
    await refreshMe();
    const pct = Math.min(100, Math.round((me.xp - me.levelFloorXp) / (me.nextLevelXp - me.levelFloorXp) * 100));
    const R = cfg.rules;
    $('#app').innerHTML = `<h1>${esc(me.username)} ${me.paid ? '<span class="badge">Pro</span>' : ''}</h1>
      <div class="card"><div class="row sp"><b>Level ${me.level}</b><span class="mut">${me.xp} / ${me.nextLevelXp} XP</span></div>
        <div class="bar"><i style="width:${pct}%"></i></div>
        <p class="mut" style="margin-bottom:0">🪙 ${me.credits} credits · 🔥 ${me.streak}-day streak (daily streak = bonus XP, up to 7 days)</p></div>
      ${me.paid ? `<div class="card"><b>You're a Pro member 🎉</b><p class="mut">Unlimited reviews and up to ${R.paidGames} listed games. Thank you for supporting Cool Blue.</p></div>` : `
      <div class="card"><b>Go Pro</b><div class="price">${esc(cfg.price)}</div>
        <ul class="ticks"><li>Unlimited daily reviews (free: ${R.freeDailyReviews}/day)</li><li>List up to ${R.paidGames} games (free: ${R.freeGames})</li><li>Pro badge on the leaderboard</li><li>+5 bonus credits to boost your first game</li></ul>
        <button class="btn gold" id="pay">Upgrade</button></div>`}
      ${me.admin ? `<div class="card"><b>Admin</b> <a href="#/admin">open admin panel</a></div>` : ''}
      <p><button class="btn ghost" id="out">Log out</button></p>`;
    const pay = $('#pay'); if (pay) pay.onclick = act(async () => {
      if (cfg.mock) { await api('/dev/upgrade', {}); await refreshMe(); return views.me(); }
      const r = await api('/upgrade-link'); if (!r.url) throw new Error('Payments are not set up yet.'); location.href = r.url;
    });
    $('#out').onclick = act(async () => { await api('/logout', {}); me = null; nav(); location.hash = '#/'; });
  },

  async admin() {
    const o = await api('/admin/overview');
    $('#app').innerHTML = `<h1>Admin</h1><div class="card">Users ${o.users} · Pro ${o.paid} · Games ${o.games} · Reviews ${o.reviews} · Revenue $${(o.revenueCents / 100).toFixed(2)}</div>
      <div class="card"><b>Reported reviews</b>${o.reported.map(r => `<div class="review"><b>#${r.id} ${esc(r.reviewer)}</b><p>${esc(r.body)}</p><button class="btn sm ghost" data-del="${r.id}">Delete review</button></div>`).join('') || '<p class="mut">None.</p>'}</div>
      <div class="card"><label>Username</label><input id="au"><p class="row"><button class="btn sm" id="ban">Ban user</button><button class="btn sm gold" id="grant">Grant Pro</button></p></div>`;
    document.querySelectorAll('[data-del]').forEach(b => b.onclick = act(async () => { await api('/admin/delete-review', { id: b.dataset.del }); views.admin(); }));
    $('#ban').onclick = act(async () => { await api('/admin/ban', { username: $('#au').value }); toast('Banned'); });
    $('#grant').onclick = act(async () => { await api('/admin/grant', { username: $('#au').value }); toast('Granted'); });
  },
};

function reviewForm(g, remaining) {
  clearInterval(timer);
  const card = $('#g' + g.id);
  let rating = 0, left = remaining;
  card.innerHTML = `<b>${esc(g.title)}</b><p class="mut" style="margin:4px 0">Play the game in the Roblox tab that just opened.</p>
    <div id="cd" class="pill" style="display:inline-block;margin-bottom:6px"></div>
    <label>Rating</label><div class="star-pick">${[1, 2, 3, 4, 5].map(n => `<button data-s="${n}">★</button>`).join('')}</div>
    <label>Your feedback (what's fun, what's confusing, what would you change?)</label><textarea id="fb" maxlength="${cfg.rules.maxReviewChars}"></textarea>
    <div class="mut" style="font-size:12px" id="cc"></div>
    <p><button class="btn" id="send" disabled>Submit review</button></p>`;
  const upd = () => {
    const len = $('#fb').value.trim().length;
    $('#cc').textContent = `${len}/${cfg.rules.minReviewChars} minimum characters`;
    $('#cd').textContent = left > 0 ? `⏳ Keep playing: ${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}` : '✅ You can review now';
    $('#send').disabled = left > 0 || !rating || len < cfg.rules.minReviewChars;
  };
  card.querySelectorAll('[data-s]').forEach(b => b.onclick = () => { rating = +b.dataset.s; card.querySelectorAll('[data-s]').forEach(x => x.classList.toggle('on', +x.dataset.s <= rating)); upd(); });
  $('#fb').oninput = upd; upd();
  timer = setInterval(() => { left = Math.max(0, left - 1); upd(); if (!left) clearInterval(timer); }, 1000);
  $('#send').onclick = act(async () => {
    const r = await api(`/games/${g.id}/review`, { rating, body: $('#fb').value });
    toast(`+${r.xp} XP, +${r.credits} 🪙${r.streak > 1 ? ` · ${r.streak}-day streak 🔥` : ''}`);
    await refreshMe(); views.discover();
  });
}

async function refreshMe() { me = (await api('/me')).user; nav(); }

async function route() {
  clearInterval(timer);
  const name = (location.hash.replace('#/', '') || 'home').split('?')[0];
  const needsLogin = ['discover', 'mine', 'leaderboard', 'me', 'admin'];
  if (needsLogin.includes(name) && !me) { location.hash = '#/login'; return; }
  nav(); window.scrollTo(0, 0);
  try { await (views[name] || views.home)(); } catch (e) { toast(e.message, true); if (e.status === 401) { me = null; location.hash = '#/login'; } }
}
window.addEventListener('hashchange', route);
(async () => { cfg = await api('/config'); me = (await api('/me')).user; route(); })();
