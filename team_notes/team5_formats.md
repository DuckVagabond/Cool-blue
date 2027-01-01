# Formats research (searches run 2027-01-01; nearly all sources = vendor blogs, i.e. FOLKLORE unless marked OFFICIAL)

## Evidence
1. First 2 s. Vendor blogs: decision window ~1-2 s, faceless videos need curiosity from the very first element (motion/sound/visual pattern interrupt, not personality); avoid logo/brand intro, slow build, "Did you know?"; visual change at least every 2 s. [vidpal.ai/blog/how-to-improve-retention-on-faceless-videos-2026; gofaceless.ai/en/blog/mastering-first-impressions-two-second-rule; viibeo.com/blog/how-to-write-faceless-tiktok-scripts-for-retention-2026] FOLKLORE. Stats like ">70% of retention set in 2 s" or "35-40% hook rate" are unverified vendor numbers.
2. Text-message story format: messages appear one by one (each a micro-question), voiceover, usually over a satisfying/ASMR background; 15-60 s; "who was wrong?" drives comments. [clippie.ai/blog/make-fake-text-story-videos-ai-2026; korpi.ai/blog/how-to-make-text-message-story-videos] FOLKLORE (sellers of AI tools). No evidence found on whether the satisfying background itself raises retention.
3. Length. No official guidance. Vendor data conflict: ~30 s best engagement, 2-3 min most views (socialinsider.io/blog/how-long-are-tiktok-videos); calculator estimates short clips complete far more and loop more, labelled estimates (ttcalculator.net/learn/completion-rate-by-video-length). Consensus: completion and rewatch matter more than a fixed length; beginners 15-30 s (pippit.ai). FOLKLORE.
4. Policy. YouTube renamed "repetitious" to "inauthentic content" 15 Jul 2025; mass-produced/templated content is demonetization risk, enforced at channel level; AI supporting your own characters/scripts is allowed; clarified Jul 2026 (tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update; vidiq.com/blog/post/youtube-reused-content-policy-guide). Secondary reporting of an official rule. TikTok: requires disclosure of realistic/significantly AI-edited content; not reported to downrank merely for AI (socialpilot.co/blog/how-social-media-platforms-handle-ai-slops). Reports that ~60% of videos shown to new accounts are "AI slop" (headline only, unverified). Our procedural drawings are not realistic, but 65 near-identical templated clips is the exact "mass-produced" signature: vary formats.
5. Mascot. I found NO source either way on flat cartoon mascots. Inference only: a static mascot is a "generic template" look and gives no motion/sound event at 0:01. The bigger signal is that 65 videos with varied topics all got the same 0:01 exit, so the problem is the opening frame/sound, not topic. Scam-awareness niche is crowded: 60% of users see a scam weekly (F-Secure via expressvpn.com/blog/tiktok-scams), so the topic is familiar; a specific, personal-feeling stake beats generic advice.

Gap: no official 2026 source on first-2-s retention; treat everything as hypotheses to A/B (same topic, different openings).

## Three formats, ranked by expected retention (my judgment, not data)

### 1. Fake text thread + ticking countdown ("she has 10 seconds", ~14 s)
Screen = phone UI drawn in Python; scammer messages land with sounds. Countdown is the loop/stakes device.
- 0.0 s: FIRST FRAME already mid-action: unknown-number bubble "Mom I lost my phone, send $400 NOW" fully visible, red "9" timer, hard phone buzz + notification ding at frame 0 (no silence, no intro).
- 0.5 s: second bubble pops with shake; timer 8.
- 1.0 s: typing indicator "..." on the reply side; voice (first word, no greeting): "Don't."
- 1.5 s: text zooms 1.15x, caption "WOULD YOU SEND IT?"
- Then: 3 red-flag callouts circled one by one (about 2 s each), verdict at 11 s, last frame = first frame (loop; ends on "Mom I lost my ph-" cut mid-word so it rewatches).
- Audio: notification SFX, low ticking pulse synthesized, TTS fast (1.15x) voice, no music until 10 s.
- Build: phone/chat renderer (bubbles, typing dots, timer), SFX synth (ding, buzz, tick), caption burner, loop-cut ending.

### 2. First-person storytime over procedural satisfying background (~18-22 s)
"I almost lost $2,000 because of one text." Text lines appear one per beat over falling-sand/physics-ball background.
- 0.0 s: background already moving, sand falls, a single white word fills screen "ALMOST." + thud SFX.
- 0.4 s: voice starts immediately on the story's worst moment ("They had my bank's name. And my code.").
- 1.0 s: first chat bubble slides in over the background; ball hits sync to each bubble.
- 2.0 s: caption "Read the last line" (open-loop).
- Payoff line withheld to ~16 s; final frame flows into the start (sand continuous) for loop.
- Audio: TTS plus generated low lo-fi pad, ball-hit ticks synced to words.
- Build: falling-sand/ball physics renderer (numpy/pymunk), beat-synced event timeline, word-timed captions.

### 3. Quiz/poll "Real or scam? 3 texts" (~15 s)
- 0.0 s: three message cards on screen, first card flashes with buzzer SFX; big "REAL or SCAM?"
- 0.8 s: voice "Number one." 1.5 s: 3-2-1 timer bar begins.
- Each card: 3 s think bar, stamp SCAM/REAL with punch sound, 1 line why. Ends "Comment your score", last card reveals wrong-looking answer to reward rewatch.
- Audio: game-show stings, ticks, stamp thud. Build: card renderer, stamp animation, timer bars, SFX.

Rules for all: no mascot in first 2 s (optional small cameo later), sound at frame 0, visible motion every 1-2 s, voice first word is the conflict, 12-22 s, loop last frame to first, vary layout and voice per video to avoid "templated" look, disclose AI voice if the platform toggle applies. Test plan: same script with 3 openings, 5 videos each, compare 2-s hold.
