# Launch guide

## Pricing: what I recommend
**Free to join + one-time Pro at $2.99 (launch price), later $4.99.**
- Weekly subscriptions are the worst fit here: the value is a community, people churn fast, and a weekly charge feels like a trap to a young audience.
- A 99¢ charge is mostly eaten by card fees (~30¢ + ~3%). $2.99 keeps ~$2.60.
- Free tier solves the empty-room problem: you need members before anyone pays.
- Goal "first $1": 1 sale at $2.99 beats it. Aim for your first 5 Pro members from X and Discord.
- Later, once there are 200+ active members, test a monthly option.

## Stripe setup (about 10 minutes)
1. Create a Stripe account → Product catalog → add product "Cool Blue Pro", $2.99 one-time.
2. Payment Links → create a link for it → copy the URL into `STRIPE_PAYMENT_LINK`.
3. Developers → Webhooks → add endpoint `https://YOURSITE/api/stripe-webhook`, event `checkout.session.completed` → copy the signing secret into `STRIPE_WEBHOOK_SECRET`.
4. Test with Stripe test mode first.

## Discord setup
1. Discord → "+" → Create My Own → For a club or community. Name: **Cool Blue**.
2. Channels: `#welcome-rules`, `#announcements`, `#show-your-game`, `#need-feedback`, `#feedback-given`, `#general`, `#bug-reports`.
3. Roles: `Founder` (you), `Pro`, `Member`. Turn on Community in Server Settings and set a verification level of "Medium".
4. Rules to post: be honest but kind; no fake reviews; no begging for follows; no alt accounts; no links to scam sites.
5. Create a never-expiring invite (Invite → edit link → Never) and put it in `DISCORD_URL`.
6. Tip: when someone goes Pro, give them the `Pro` role by hand at first.

## Launch plan (first 2 weeks)
1. Deploy, log in as yourself, list your own game or a test game.
2. Invite 10 friends / X followers personally by DM. A community of 10 who truly review beats 200 who don't.
3. Post on X (below). Reply to small Roblox dev accounts and offer to review their game first.
4. Be the most active reviewer yourself for the first week.
5. Post weekly: "Top reviewers this week" screenshot of the leaderboard.

## X post drafts
- "I'm building a free playtest exchange for Roblox creators. You play someone's game for 3 minutes, leave honest feedback, earn XP. Then others do the same for yours. Looking for my first 20 testers 🧊 [link]"
- "Roblox devs: how many people have actually *played* your game and told you what they think? Cool Blue fixes that. Free to join. [link]"
- "Day 1 of building Cool Blue in public: 0 users. Day 7: ? Follow along."

## Important
Always keep the focus on real playtesting and feedback. Do not market it as follow-for-follow or visit-farming; Roblox's rules prohibit artificial engagement, and the site is designed around real play. Re-read the Roblox Terms of Use and Community Standards before launch.
