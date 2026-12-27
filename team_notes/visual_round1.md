# Visual director: prioritized upgrades (shared/ez.py unless noted)

Observed in hacked/qa_sheet.jpg: the sheet shows the same layout every shot (phone left, prop right at ~y740, small 26-34px side labels), the stage is empty for the first beat of most shots, the duck is tiny and sits in the same corner, and the hook title is small and sits behind/near props.

1. Hook frame rebuild (S-M): run() hook branch (~l.700-715) plus kit.bigtext. Make the title 1.6x bigger, centered at y~420 with a thick stroke, and add a "pattern interrupt" in the first 0.4 s: hero icon slams in at scale 1.4 with a screen shake, a red flash, and a riser SFX. The title appears at t=0, not on a fade. Effect: stronger first-second retention, the biggest single lever.
2. Layout variety (M): add shot templates in draw_item or a LAYOUT key in specs (center-hero, split top/bottom, phone-right, full-width card). Today every spec hard-codes phone at (400,740). A helper `layout("hero"|"split"|"swap", items)` that remaps x/y per shot would let specs vary without rewriting them. Effect: removes the repetitive feel.
3. Constant motion (M): add a slow camera push-in (scale 1.0 to 1.06 over the shot) in the ctx.save/scale block around l.692 (z currently only does a 0.2 s punch). Add per-shot parallax drift on the bg(), plus a `float` default on every icon item in pop() (l.447) when no anim is set. Add a 'cut-in' zoom to 1.12 on the focus item (focus_of already exists) at the trigger word. Effect: kills the static mid-video feel.
4. Bigger, safer type (S): draw_item "text" default size is 66-70; push to 84-96 and raise outline sw. Side labels in "num", "bar", "card" (fs 34, l.~480-500) should be >=52. Fix touching: in "text" items, add a collision pass in prep_items (l.617): after resolving items, nudge a text's y by (icon size/2 + 40) when its box overlaps an icon's box. Effect: fixes text touching icons and readability on phones.
5. Icon contrast + real icons (M): icon() (l.147) draws no backing. Add an auto "halo": a light radial glow or white 8px outline behind any icon on dark scenes (scene_neon, scene_bedroom), switched by good/bad. New icons to add near ic_laptop/ic_qr (l.135-145): earbuds, cable/plug (ic_plug), router, bell, key, camera, battery. Stop using ic_mic for earbuds and ic_wifi for cables. Effect: icons match narration, no dark-on-dark.
6. Real end-card with comment question (M): end shot is currently a loop of the hook (items[8] = items[0], title fades back at l.~706). Keep the loop but add a 1.5 s question card in the last shot: "Which one do you do? 1 or 2?" or a vote A/B, drawn with a big speech item, plus an arrow to the comments and a "Follow for part 2" chip. Spec key QUESTION=("Do you do this?", "Yes / No in comments"). Effect: comments and follows, which drive engagement signals.
7. Thumbnail/cover (S-M): main() cover branch (l.~727) renders shot 0 at lt=1.0 which is mid-animation. Render a dedicated cover: 2-3 word title at 160px, hero icon at 1.5x, an accent color band behind the title, drawn at fully-popped state (cover=True already forces lt=2.2). Export 1080x1920 plus a 3:4 crop safe zone check. Effect: better profile grid and sharing click-through.
8. Progress/payoff polish (S): fire the result pill (l.~715) with a 1.2x overshoot plus burst; add a before/after split in the "res" shot (left dull, right bright via the good flag) and a quick whip-pan transition() with a 2nd variant (zoom-punch) chosen per boundary. Effect: more satisfying payoff, fewer same-looking cuts.

## Pre-publish contact-sheet QA checklist
- Frame 1 (cover): readable at thumbnail size (about 150px wide)? Title fully inside, props fully formed?
- First 1 s: is something moving and a hook word visible? No empty stage in any shot.
- Every shot: the icon matches what the line says (no stand-ins); prop colors contrast with the scene.
- No text touching or overlapping an icon, the duck, the HUD bar, or a badge; the smallest on-screen text is legible on a phone (>=48px).
- Captions inside 960px width and not hidden behind props; the caption does not cover the main prop.
- At least 3 different layouts across the 9 shots; shots 4-6 not identical to 1-3.
- Mistake vs fix states differ visibly (color, mood, mark); every check/cross appears on its trigger word.
- Last frame matches the first (loop) and the end-card question is present and not clipped.
- Audio: loudness about -14 LUFS (qa.py), no clipping, SFX not on top of the voice; total length under ~22 s.
- Factual/safety wording (no diagnosis claims, "not advice" where needed); the topic is not Minecraft.
