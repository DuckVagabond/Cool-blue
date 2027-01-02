# Batch of 15 videos: improvement log
Judged from my own review of rendered frames and QA numbers (no audience data is available to me).

| # | Video | Change introduced | Why |
|---|-------|-------------------|-----|
| 1 | coffee | New `shared/ez.py` engine: recurring duck mascot, 30-icon library, declarative specs, auto badges/SFX, cover.png, `qa.py` contact sheet + loudness check, loudness normalised to about -14 LUFS | Brand consistency, faster production, objective checks |
| 2 | eyes | Cut transition (accent wipe), per-video music progression/tempo, sad-duck eyebrows fixed (looked angry), bigger props | Audio/visual variety, readability |
| 3 | laundry | Concrete result pill in the payoff shot ("smells fresh") | Quantified payoff is more convincing |
| 4 | storage | Duck hops on fixes and shakes on mistakes | Mascot reacts to the content |
| 5 | language | Text auto-fit (numbers like "2000 videos" ran off screen in storage), speech-bubble and waveform primitives, hook props shifted down so they never touch the title | Layout bugs found in my review of eyes/laundry/storage |
| 6 | speaking | Sound effects synced to what happens on screen (ding on every check, buzz on every cross, coin tick on counters) instead of fixed times | Audio now matches the visuals |
| 7 | windows | Items appear exactly when the voice says the matching word (word-triggered timing) and SFX follow | Visuals were previously on fixed timers, not tied to the narration |
| 8 | fuel | Duck's eyes follow the main object on screen; gauge primitive; word-triggered timing on all items | Mascot feels attentive, not static |
| 7b | (all) | Hook titles auto-fit the screen width; first prop of each shot appears immediately (no empty stage) | Seen in windows review |
| 9 | inbox | Duck sad face redrawn (it read as angry); cover thumbnails show props fully formed; first prop of a shot always appears immediately | Review of cover.png |
| 10 | sunscreen | Seamless loop: the last frame now matches the first (title fades back in, hook prop pre-placed, same mood and HUD) | The old loop jumped from an empty stage to a full one |
| 11 | inbox | Captions auto-shrink to fit 960 px (long triples were clipping) | Seen on 'unsubscribe from everything' |
| 12 | eggs, slides | Per-video palette/pattern + sync props; slides adds mic/speech primitives | Visual variety between videos |
| 13 | overheat, water | Topics picked from the user's profile recording (phone/tech videos get the most views); props moved clear of the duck/gauge overlap | Battery video had 559 views, money/career 5–25 |
| 14 | charger | NO_MASCOT mode: props scaled 1.3x and centered, no duck, for an A/B test against duck videos | See duck discussion in chat |
| 15 | camera, data | Cuter duck (CUTE flag): big head, shiny eyes, blush, tuft | User request; compare against plain duck and no-duck |
| 16 | cold, lostphone, cafe | Full-screen illustrated scenes (snowy night, city street, cafe), big hero phone, small duck in a corner | Test: the two best-performing videos (battery 560, robin 363) were scenes, not flat prop layouts |
| 17 | diamonds, bedphone | Mine and bedroom scenes; diamonds uses the reference's curiosity hook ('X at the end!') with the reveal as the last payoff | Reference video had 50k views |
| 18 | cantsleep, snooze | Reused the bedroom scene from the bed-scroll video (which got a lot of views quickly) with relatable night/morning habits | Repeat what worked; watch for audience fatigue on the same scene |
| 19 | fridge, focus | New daylight scenes (kitchen, office desk); the mistake state is a dull daylight, the fix state a sunny shaft of light; duck moved off props | User request: different scene, more daylight |
| 20 | weekend, shutdown | Friday-themed pair; new park daylight scene; desk window shortened so the title sits on the wall | User: focus is a good video for Fridays |
| 21 | busybrain | New living-room scene; SIGN/TIP badges instead of MISTAKE/FIX; framed as signs + a visit-a-doctor tip, with 'not a diagnosis' on screen, instead of 'proof you have ADHD' | A video cannot diagnose anyone; the original framing was misleading |
| 22 | thirsty | Same signs-and-tips format as busybrain on a safer topic; kitchen scene; 'not medical advice' in the closing line | Format follow-up |
| 23 | tracking | Dark neon scene (magenta for mistakes, cyan for fixes) | Profile recording: dark videos 58-106 views vs bright 0-21 (confounded by recency; lostphone dark but 2) |
| 24 | slowphone, scamtext | Two more dark, phone-first videos (neon and night bedroom) following the dark/phone pattern in the profile data | Phone + dark did best so far |
| 25 | notifs | Dark neon phone video on notification overload, built on request while followers were flat | Unmeasured |
| 26 | batterydrain | Battery topic (the top performer, 561 views) redone as a dark scene with a cute duck and a battery countdown (100% to 1%) in the hook | Unmeasured |
| 27 | chargeport, hacked | Two dark phone videos; icons matched to each line and trigger words checked against the narration. hacked is a signs-and-tips format with a 'check, don't panic' ending | Unmeasured |
| 28 | diamonds2 | Tighter rewrite of diamonds (24+ s to 20.6 s, shorter lines, payoff sooner) in the 50k-view clip's category | Unmeasured |
| 29 | netherite, earbuds | Second Minecraft tip in the proven curiosity-hook format (ancient debris, Y 15) plus a dark neon audio-care video | Unmeasured |
| 30 | screentime, backup | Back to dark phone topics after Minecraft flopped (2 views each); two relatable pain-point hooks | Unmeasured |
| 31 | laptopslow, qrscam, publicwifi | Added two new engine icons (laptop, qr) so visuals match the topic instead of stand-ins; kept dark phone/tech pain-point hooks; fixed text/icon overlaps found in review | Unmeasured |
| 32 | subs, bankcall, fakeshop | Three more dark pain-point videos (money leak, phone scam, shopping scam); fakeshop's dark cart icon swapped for the bag after review | Unmeasured |
| 33 | familycall | Team build (strategy + script + visual agents, manager decided). New engine features: bigger hook title (HOOKSCALE), red pattern-interrupt flash (FLASH), on-screen end-card vote question (QUESTION), spoken 'Send this to your mom' share line, 3 layouts per video. Notes in team_notes/ | Unmeasured |
| 34 | scamquiz | Swarm round (4 research agents): new quiz format 'Scam or Legit?' with fake chat screen (new sms item with flagged bubbles), camera push (PUSH), safe-zone caption and bar placement (CAP_Y/HUD_Y, mascot off the right button column). Notes in team_notes/swarm2_*.md | Unmeasured |
| 35 | tollscam_tt, tollscam_yt | Two platform cuts, built from TikTok analytics of familycall (avg watch 7.6 s of 23.2 s, 8% finished, drop at 0:01): fake lock-screen notification item with flagged banners (lock), SAFE-ZONE layout profiles (CAP_Y/CAPSIZE/HUD_Y None/TOP_DY/YSHIFT), bigger captions (92 px), shorter scripts (20 s vs 22 s), TikTok comment end card vs YouTube subscribe end card. Team notes in team_notes/team3_*.md | Unmeasured |
| 36 | duck1_tt, duck1_yt | Strategy pivot to a story series (Duck Gets Scammed ep 1): victim story, fox villain, cliffhanger, 3 rules. Based on team-4 reports (team_notes/team4_*.md, STRATEGY.md) | Unmeasured |
| 37 | duck2_tt, duck2_yt | Series ep 2 (fake bank call), score line Duck 1 Fox 1, continues ep 1 cliffhanger; hook text visible at frame 1 | Unmeasured |
| 38 | duck3_tt, duck3_yt | Series ep 3 (fake delivery fee text), score Duck 2 Fox 1, fixes: hook box vs title overlap | Unmeasured |
| 39 | duck4_tt, duck4_yt | Hook test: new HOOKTEXT option replaces the title card with a huge hook line visible at frame 1 (response to analytics: avg watch 5.2-5.8 s, drop at 0:01) | Unmeasured |
| 40 | thread1_tt, thread1_yt | Format test after ep4 analytics: 15 s (was 22), text-thread + countdown, HOOKSFX buzz/ding at frame 0, voice 1.18x (config speed), no story mascot focus, loop-free end question. Team-5 notes | Unmeasured |
| 41 | insouts_tt, insouts_yt | Whole new approach: silent text-only list (no voice, no mascot), 12.8 s, timely New Year 'ins and outs' format, saveable/shareable, confetti+SFX at frame 0, new renderer shared/listvid.py | Unmeasured |
| 42 | thread2_tt, thread2_yt | After insouts flop (avg watch 3.1 s, 2.15% full) and thread1 (365, best recent): curiosity-gap quiz 'one of these texts is a scam', answer withheld to 10 s, countdown, HOOKSFX, voice 1.15x, 16.5 s | Unmeasured |
| 43 | pov1_tt, pov1_yt | Radical change after 10 formats stuck at ~300 views: bright first-person phone screen-recording simulation (finger taps, look-alike page, code banner, loss alert), new renderer shared/povvid.py, labelled dramatization, 18 s; also corrected thread1 (171 of 365 views were bonus) | Unmeasured |
