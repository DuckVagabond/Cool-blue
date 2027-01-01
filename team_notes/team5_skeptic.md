# Skeptic report (team5)

## 0. Numbers first
- Avg watch/length: ep4 4.9/22.3 = 22%; ep1-3 27%/29%/25%; familycall 33%. All 4 new videos are at or below the old one; removing the title card (ep4) did NOT help (4.9 vs 5.2-5.8 s). The "first second" fix has already failed once, n=1.
- Views are flat at 263-307 no matter the topic, age (13-21 h) or hook = suspicious. Poisson sd at 280 is ~17 (6%); observed spread is that tight, so allocation is fixed-size, not audience-driven.
- Non-finishers: ep1 (5.8 - 0.091*21.5)/0.909 = 4.2 s; ep4 (4.9 - 0.056*22.3)/0.944 = 3.9 s. Leavers watch ~4 s on average, not 1 s. "Stopped at 0:01" describes the modal drop, not the mean. Mix: some bounce at 1 s, many leave at 4-10 s. Fixing only second 1 cannot lift avg much.
- Finishers: 5.6% x 263 = ~15 people; ep1 ~25. Sampling error on a 6% rate at n=280 is +/-2.8 pts, so 9.1 vs 6.4 vs 6.4 vs 5.6 is noise.
- Avg-watch SE ~0.4 s (assuming sd ~6 s). Two videos differ "really" only if >~1.1 s apart.
- Play time / views (ep1 1833 s/275 = 6.7 s) exceeds reported avg 5.8 s by ~13%: replays or rounding; do not over-read seconds.

## 1. Alternatives to "first second is the gate" (fit the same numbers)
| # | Alternative | Cheap test |
|---|---|---|
| A | Fixed cold-start pool (~270-300 views) regardless of content; retention only decides expansion. Gate is real but views tell us nothing | Already supported: flat views. Test: any variant giving >400 organic = signal; else null |
| B | Low-intent/passive For You viewers (98.6% FYP, 0.7% profile): swipers who give 4-6 s to everything. Avg 5 s may be near the pool's floor for ANY content | Check a benchmark: watch a strong competitor-style video's stats? Not possible. Instead: post one video with a dead-simple loop/very short length; if avg stays ~5 s on 12 s, audience floor, not content |
| C | "0:01" note is a generic TikTok insight template that fires for most low-retention videos | Can't test directly; ignore it as evidence. Compare curve shape instead (screenshot) |
| D | Audio/voice starts late or is TTS-flat; silent-scroll viewers leave | Exp 2 (voice vs text-only) |
| E | Template/AI-voice/flat-cartoon content down-ranked or low-quality-tagged account-wide (65 videos, 12 followers, rapid-fire posting, scattered niches) | Human-like/real footage video (Exp 3); if views also change (not only retention) it's account-level |
| F | Account trust score / prior 60 unrelated videos set low distribution ceiling; new account bonus fading (bonus views were 40-68%) | Compare organic vs bonus line per video; a brand-new clean account is the only clean test (costly) |
| G | No followers -> no seed engagement from warm audience | Untestable cheaply; accept. 0 followers implies no social proof |
| H | Length: 22 s is too long for a cold audience whose attention is ~5 s | Exp 1 |
| I | Topic/premise (scam education) is low appeal to a cold audience; cartoon duck story is "explained," not entertaining | Exp 4 changes hook word only; full topic test needs more videos |

A+B+F explain flat views and low watch with zero content involvement. Our diagnosis ignores them.

## 2. What good looks like
- Current: ~5 s of 22 s = 22%, finish ~6%. For a 22 s video, good cold-start retention is roughly avg watch >=50% (11 s), finish >=25-30%, 3-s hold >=60-70% (heuristic, not verified from data; blogs disagree).
- If viewers give ~5 s regardless (alt B), a 12 s video yields ~40% avg and likely ~15%+ finish without any content change. Retention-as-a-percent is gamed by shortness; TikTok's expansion logic reportedly cares about completion. Implication: 10-15 s, one beat, loopable, ends on the payoff. Each 22 s episode gives up the only metric we can move.

## 3. Experiments (max 4 videos, one variable each, same topic/template otherwise; baseline = ep4 or ep1 stats)
1. Length: same script cut to 12-13 s vs the 22 s baseline. Metric: finish %, avg watch %.
2. Voice: same 13 s video, text-only captions + music, no voice. Compare vs #1.
3. Visual: human-like/real stock footage or hand/phone POV instead of cartoon duck, same script/length as #1.
4. First word: same as #1 with spoken first word = shock payoff ("$400 a day." spoken at frame 1, no intro).
Order: run #1 first; it becomes the control for 2-4 (sequential, so dependence on #1 result; accept).
Decision rules (pre-registered; views ~280 each):
- Signal only if finish % >= 15% (i.e. ~2x baseline, ~42 finishers vs 17) OR avg watch % >= 45% OR organic views >=450. Anything smaller = noise; do not "conclude."
- Follows/likes: unreadable (expected 0-2). Ignore.
- If #1 improves: keep 13 s for all. If none of 4 moves finish to >=15%: conclude content-independent (A/B/F), stop template tweaking, consider new account or fresh niche.
- Each test n=1 per arm; a real win needs a repeat. Caveat: confounded by time of day, recency, account state.

## 4. STOP doing
- Stop calling one hook/title-card change "the test"; ep4 already falsified it at n=1.
- Stop making 22 s episodes and 10-episode series on faith; stop listing 4-6 s differences as findings.
- Stop reading "0:01" as a diagnosis; stop leaning on views/likes (<1% rates, 0-2 events).
- Stop publishing the same duck template daily: 65 posts/12 followers suggests volume is not the bottleneck; fewer, better tests.
- Stop spending on Promote/bought views, and stop reading bonus views as organic.
- Stop new research reports from marketing blogs; only own analytics count.
