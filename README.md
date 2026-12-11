# 🧊 Cool Blue

A playtest exchange for Roblox creators. Members play each other's games, leave real feedback, earn XP / credits / streaks, and spend credits to boost their own game. Free to join; **Pro** (one-time payment) unlocks unlimited reviews and more game slots.

Zero dependencies. Node 22.13+ only (uses built-in `node:sqlite`).

## Run it locally (no Roblox, no payments needed)
```bash
npm run dev        # http://localhost:3000, MOCK mode: log in as any name
npm test
```

## Deploy it (real mode)
1. Host anywhere that runs Node and offers a **persistent disk** (SQLite lives in `data/`). Cheap options: Railway, Fly.io (volume), a small VPS. Free tiers without a disk will lose your data.
2. Set environment variables:

| Variable | What |
|---|---|
| `NODE_ENV` | `production` (enables Secure cookies, needs HTTPS) |
| `DB_FILE` | path on the persistent disk, e.g. `/data/coolblue.db` |
| `ADMIN_USERS` | your Roblox username (comma-separate for more) → unlocks `/#/admin` |
| `STRIPE_PAYMENT_LINK` | Stripe Payment Link URL for the Pro product |
| `STRIPE_WEBHOOK_SECRET` | signing secret of a Stripe webhook pointing to `https://YOURSITE/api/stripe-webhook` for `checkout.session.completed` |
| `PRICE_LABEL` | text shown on the site, e.g. `$2.99 one-time` |
| `DISCORD_URL` | your Discord invite link (shows a button on the home page) |
| `MIN_PLAY_SECONDS` | default `180` |

3. `npm start`. Do **not** set `MOCK_ROBLOX` in production.

Login works by asking the user to paste a code into their Roblox profile "About" section (no passwords stored).

## Economy (edit `RULES` in `server.js`)
- Review a game: +10 XP, +1 🪙, daily streak bonus up to +14 XP
- Owner marks review "helpful": reviewer gets +5 XP, +1 🪙
- Boost your game 24h: 3 🪙
- Free: 3 reviews/day, 1 game. Pro: unlimited reviews, 3 games, +5 🪙

See `docs/LAUNCH.md` for pricing advice, Discord setup and launch posts.
