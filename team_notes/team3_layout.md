# Layout / safe-zone report (1080x1920)
Sources (searched 2026-12-29; no official TikTok spec found, third-party numbers disagree):
- TikTok: bottom 270-660px (most ~380-450), right 65-180px (one: 180px wide column from y=840), top ~240. https://rightblogger.com/blog/tiktok-safe-zone-template , https://reap.video/blog/short-form-video-safe-zones , https://www.revid.ai/tiktok-safe-zone , https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide
- YT Shorts: Google diagram as cited by Strike Social/Socialync/Revid: top 288, bottom 672, left 48, right 192. Others: bottom 390-461, right 130-173. https://strikesocial.com/?p=264470 , https://www.revid.ai/youtube-shorts-safe-zone , https://admanage.ai/youtube-shorts-safe-zone
- Disagreement: bottom 380 vs 672. Longer TikTok captions grow the covered area. Use conservative values.

## Problems in current videos
- shared/ez.py:754 default cap_y=1500; scamquiz/spec.py CAP_Y=1360 sits at the TikTok edge (covered >~1470) and inside YT's 672 zone (>1248). Caption size is fixed 72 (hq.py:62; kit.py overlay calls caption3 without size), max 3 words -> small on phones (see scamquiz qa_sheet).
- ez.py:751 / kit.py:46 hudbar default y=1610 (spec HUD_Y 1470): the bar is in the TikTok/YT caption+channel zone; text 26px is illegible.
- kit.py cta y=1610 (same zone). kit.py progress y=70 and badge y=150: top bar/search/Following|For You zone.
- Mascot scamquiz MASCOT=(880,1235,0.5), familycall (880,1290,0.72): x=880 hits the right button column (x>~890), and y is in the YT bottom zone; the duck is only 0.5 scale (tiny).
- ez.py:734 label y=330 (OK on TikTok, borderline YT top 288), label size 64.
- ez.py:741-746 FLASH y=590, QUESTION y=300/410-520: fine. Hook bigtext y=400/515 fine.
- Scene art: bg furniture/sofa band fills y 1100-1500 and is wasted; sms h=760 at y=800 spans 420-1180.

## Profiles (spec values)
TIKTOK:  CAP_Y=1330, CAPSIZE=96, HUD_Y=None (hide; or 1250 at width 420 if kept), MASCOT=(170,1190,0.75) (left side, x<=300), LABELS y=330 (LABEL_SIZE 72), TITLE y=400/515 (HOOKSCALE 1.2), ITEM BOX x 120-880, y 300-1150, QUESTION y: title 300, options 410/520 (ok), END-CARD CTA/progress: progress y=250 w 840 (x 120-960), badge y=190 -> move to y=260.
  Covered: y>1470 bottom, x>900 right, y<240 top. Caption at 1330 (3 lines of 96px = 1250-1400) clears 1470.
YOUTUBE SHORTS: CAP_Y=1130, CAPSIZE=96, HUD_Y=None (hide), MASCOT=(170,1030,0.7), LABELS y=350, TITLE y=420/535, ITEM BOX x 100-860, y 320-1000 (sms h<=680 at y=660..), QUESTION title y=340, options y=450/560, progress y=300, badge y=330. Covered: y>1248 (conservative), x>888, y<288. Everything critical ends by y=1200; wasted lower space accepted.
Tip: render TikTok profile with items shifted +0 and YT with a global item y-offset of -140 (apply via ctx.translate in frame) so one spec -> two profiles; spec.PROFILE = "tt"|"yt".

## New item 'lock' (lock-screen notification)
Signature: ("lock", x, y, w, notifs, {"h":1000,"time":"9:41","date":"Tuesday, May 6","a":"float"}) ; notifs = [(app, title, body, "now")], ex ("Messages","Toll Services","Unpaid toll $6.99. Pay within 24h: tollpay-us.top","now"). Add to focus_of tuple (ez.py:466) and a draw branch after 'sms' (ez.py ~575) using pop(ctx,x,y,t,lt,...).
Draw (local coords, origin card center, w=640,h=1000, same body as sms):
- phone body: rrect(-w/2,-h/2,w,h,58) fill #05060c, stroke INK 8; wallpaper rrect inset 14 radius 46 with lingrad top #2b3a8a -> bottom #7a3f9a.
- lock icon: small padlock at (0,-h/2+70) r=18 white.
- date: text size 34 white a=.85 at y=-h/2+130; time: size 150 white at y=-h/2+250 (Poppins bold).
- notification banner for each notif j (slides in from y-120 with spring((lt-0.3-0.5j)/0.3), alpha): rrect(-w/2+34, ny, w-68, bh=170, 34), fill rgba(240,240,248,.92) (shadow: offset 0,8, rgba 0,0,0,.35); app icon rrect 56x56 r14 green #34c759 at (-w/2+68, ny+44) with white bubble; app name size 26 #5b6070 at x=-w/2+140; "now" right aligned size 24; title size 34 bold #111 at y+82; body size 30 #222638 up to 2 lines (split on '|') starting y+122. ny = -h/2+380+ (bh+26)*j.
- flag option fl={j:time}: same red outline/! badge as sms (stroke 9 #ff3b3b, circle 30).
- home-bar: rrect(-100,h/2-40,200,8,4) white .6.

## Engine additions
1. HUD hide: in ez.py:751 add `and getattr(spec,"HUD_Y",1)` -> `if kind!="res" and getattr(spec,"HUD_Y",1610) is not None`; same for cta() y via spec.CTA_Y.
2. Caption size: kit.overlay(..., cap_size=getattr(spec,"CAPSIZE",72)) -> caption3(ctx,s,lt,y=cap_y,size=cap_size); also let caption3 max chunk length be 2 words when size>=90 (tot0 limit 960 scales it down already).
3. Hero slam: spec.SLAM=("TEXT",color); in frame, for kind=="hook": bigtext([(SLAM,H_y,150*hs,col)], lt, 0.5) with scale spring from 2.0 -> 1.0 in first 0.15s, white flash 0.1s and screen shake (9*sin(lt*60)*max(0,.3-lt)); bigtext hold arg=0.5 fades it; existing title then shows after. Hook text visible at t=0 (no empty first frame).
4. Make progress/badge y spec-driven: PROG_Y, BADGE_Y (kit.py progress/badge hardcode 70/150).
5. MASCOT already spec-driven; add spec.MASCOT_FLIP or just place at left.
