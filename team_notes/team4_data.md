# Data analyst report (n=35 listed videos, ~60 posts)
## 1. Ranking and patterns
Top: battery ~560 and ~394 (old), batterydrain/battery 180, buzzing 199, subs 149, charging 107, slower 107, trackers 106. Mid (60-100): ~20 videos. Dead (<30): ~10 (wifi 1, plain 1, diamonds 2, focus 2, rejected 6, fakeshop 0, food 14, studying 25, cat 27, is-this-safe 26).
Median 89, mean 95, among non-dead (>=50, n=24) median 98, range 60-199 excluding the two old hits. Two outliers (394, 560) are 2 of 35 = 6%; both older, both battery; not reproduced by 3+ later battery clones (180, 107, 107). Regression to the mean is the default explanation.
Survives scrutiny (weakly): (a) phone/tech pain-point topics: ~85% of the >=100 group; non-phone topics mostly <100. But phone topics are also ~70% of all posts, so base rate explains much of it. (b) Minecraft x2 = 2 views each: 4 videos' worth of evidence says 'off-niche = dead' (n=2, tentative). (c) Dead tail (0-6) looks like a distribution failure (ad-hoc or flagged), not content failure: publicwifi 1 vs qrscam 74 are same format.
Noise: dark vs bright, scene, duck vs no duck, hook wording, length 20-24 s. No visual change moved the floor; differences of 70 vs 110 views at n=1 each are within random seed-test variation (Poisson sd alone ~ sqrt(100)=10, real platform variation is far larger, ~2-3x).
Date: no usable ordering given; recency confound already noted in IMPROVEMENTS (#23).

## 2. Rates
- Profile: 328 likes / ~60 posts, ~5.7k views assumed (60 x ~95) -> ~5-6% like/view (approximate; unknown denominator). Followers 12/5.7k = 0.2%.
- familycall: 404 views, 161 bonus = 40% bonus, 243 organic. Follows 2/404 = 0.5% (0.8% of organic). Saves 2 = 0.5%. Comments 0, shares 0 = 0.0% (95% upper bound ~1.2% via rule of 3 on 243-404). Avg watch 7.6/23 s = 33%, completion 8%.
- tollscam_tt: 268 views, 182 bonus = 68% bonus, 86 organic. Likes 2 = 0.7-2.3% (2/268 or 2/86). 0 comments, 0 shares.
Key: 'bonus' views are platform support top-ups for new/low accounts; the organic part (86) is BELOW the 70-180 floor. The organic audience hasn't grown; bonus inflates the cut. Treat 'organic views' as the metric. Real floor may be ~60-120 organic.
Benchmarks (rule of thumb, not from data): healthy short has 3-5% like rate, 0.2%+ share, completion >30%. We are at 8% completion, 0 shares.

## 3. What the floor means
Supported by data: every video gets a seed batch of ~70-180 (well-known mechanism: tiny test group, expansion only if completion/rewatch/shares beat threshold). Our retention (7.6 s avg, 8% finish, a drop at 0:01) fails that bar, so none expands; floor flat across topics = the test is topic-independent and the gate is retention, not topic. ~0 follows: 2 follows from 404 views; nothing to follow for (60 unrelated topics: coffee, pushups, Minecraft, scams = no niche identity; 'Follow for part 2!' has not been honored: no part 2s). Not supported: algorithm 'shadow ban', hashtags (#learnontiktok on everything), posting time (no data). The dead tail (0-6 views) could be an account/upload flag or silent spam classification from rapid-fire posting; unproven.
Cannot conclude: the 394/560 hits' cause (no retention data kept).

## 4. 4-week experiment (single account, ~4 posts/wk = 16 posts; be honest)
Reality: at ~100 views/post, detecting even a 2x change in like rate (5% to 10%) needs ~400 views per arm; a 50% completion lift needs ~200+ per arm. With 4 posts per arm per variable we can only detect large (>=2x) effects in views/avg-watch, not likes/follows. So measure per-video retention (avg watch %, completion, 2-second hold) from analytics, not likes. Pre-register: a winner is a variant with 2+ of 4 posts above the baseline 90th pct, or avg-watch% +15 pts.
Fix everything but one variable (niche = scam/phone safety, same 20 s length, same visual template, same time posted, no hashtag change):
Wk1 Hook type: 4 videos, same topic family, 2 curiosity ('X at the end') vs 2 pain/question. Metric: 3 s hold, avg watch %.
Wk2 Length: 12 s vs 20 s same script cut. Metric: completion %. (Our best lever: raise completion from 8% to >=30%.)
Wk3 Series vs standalone: 2 numbered 'Scam #1/#2' (same fake-UI template, same title card, pinned playlist) vs 2 standalone. Metric: follows/1000 organic views, profile views.
Wk4 Comment prompt: 2 with pinned/ spoken question, 2 with none. Metric: comments per 1000 organic views (expect ~0-3 either way; likely inconclusive, so run as cheap add-on, not primary).
Also: post on YouTube Shorts in parallel (its views are cleaner, no bonus), stop posting in bursts of unrelated topics, log every video in one CSV (date, topic, hook, length, organic views, bonus, avg watch, completion, likes, comments, shares, follows, saves).
Stop rules: after 16 posts if no video >300 organic views and no completion >25%, change niche/format entirely, not visuals.

## 5. Insights and mistakes
Insights: (1) Retention, not topic or art, is the gate: avg watch 7.6 s, 8% completion, drop at 0:01 ~ the problem; all else is noise. (2) Use organic views only: 40-68% of recent 'growth' is platform bonus, so tollscam's 268 flatters; the true baseline is ~85-240. (3) Only battery ever broke out (2 of 35), and nothing since has repeated it: unrepeatable luck is not a strategy; a niche + series for followers matters for monetization (TikTok needs 10k followers, 100k views/30 days or YT 1k subs, 4k watch hrs/10M Shorts views).
Mistakes: (1) 35 changes in IMPROVEMENTS.md, mostly 'Unmeasured', each changed several variables at once; zero learnable results. (2) Topic scattering (pushups, windows, Minecraft, scams) with no series or reason to follow, plus unfulfilled 'Follow for part 2'. (3) Optimizing production polish (icons, ducks, SFX, layout) while the evidence is on retention/hook; plus reading one-off 70 vs 110 view differences as signal (confounded with recency).
