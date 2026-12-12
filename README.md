# Animated explainer videos: project handoff

## Goal
Short vertical (1080x1920, 30 fps) cartoon explainer videos for X and TikTok, one animal or topic per video.
Format: a common mistake, then the fix step by step, then a "weeks later" payoff. Voiceover and captions are in English.

## Accounts
- TikTok: @duckvgb
- X: DuckVagabond
- Profile picture: realistic mallard portrait (`duck2/real.py` draws it)

## Decisions so far
- Male American English voice (Kokoro `am_michael`, speed 1.05).
- Captions: word-by-word, lowercase, white with dark outline, at the lower third.
- Labels pop in with a bounce (`label()` in `bee/common.py`).
- Style: flat cartoon with thick dark outlines, a pastel room, one camera zoom per shot.
- First second must carry a text hook (done in the betta video, to be added to the others).
- Music: simple generated plucked arpeggio, quiet under the voice (no copyright issues).
- Post spacing: a few hours between videos, 1 to 2 videos per day, reply to comments in the first hour.

## Videos made
| Video | Folder | Length | TikTok views at last check |
|---|---|---|---|
| Hamster cage setup | `work/` | 57 s | 63 |
| Bee hotel setup | `bee/` | 69 s | 25 |
| Betta fish setup | `betta/` | 46 s | not posted yet |

Learning: pet topics did better than the garden one. The betta video adds an on-screen hook and is shorter.

## Next topic ideas (not yet chosen)
Rabbit setup, ant farm, guinea pigs, axolotl, hedgehog garden, tortoise table, houseplant rescue, compost bin.

## Pipeline (per video)
1. Write `lines.json`: a list of `[shot_id, sentence]`.
2. `tts.py` makes one `vo_XX.wav` per line and `vo.json` with durations (Kokoro ONNX).
3. `render_*.py` draws every shot with cairocffi and pipes raw frames to ffmpeg, one mp4 per shot in `scenes/`.
   Test first with `python3 render_x.py still shot_id:seconds ...`, then `python3 render_x.py run 0 1 2 ...`
   (run odd and even shots in two parallel processes, about 40 s total).
4. `audio.py` places each voice line at its shot start, adds generated music, writes `mix.wav`.
5. Concat the scene files with `ffmpeg -f concat -c copy`, then add the audio with `-c:v copy`.

## Requirements
- Python 3, `pip install cairocffi kokoro-onnx soundfile numpy`
- ffmpeg
- Poppins font installed (used for all text)
- Kokoro model files (download once):
  - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx
  - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin

## Known issues to clean up
- All paths are hardcoded to `/home/claude/work`, `/home/claude/bee`, `/home/claude/betta`. Make them relative.
- `betta/render_betta.py` imports the room background from `work/render.py` (importing it also runs its shot setup).
  Better: move the shared helpers and the room into one module.
- `work/render.py` is the oldest and holds the hamster and room drawing; `bee/common.py` is the shared helper module extracted from it.

## Idea discussed: automation
Auto-posting is possible through the X API (pay-per-use, about $0.015 per post, media upload pricing unclear), but a new custom
animation is needed per topic, and one video per hour would look like spam. A batch approach (make 5 to 10 videos, schedule them)
is simpler. Not built yet.
