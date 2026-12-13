# Little World

Child-mode app for the user's young kids (1.5–5). Private family use. **Browser prototype now;
the real app will be Flutter** (Android Lock Task / iOS Guided Access to block Home).

## Decisions (2026-12-12)
- Accidental presses become surprises: Back → Bobo "Peekaboo!", rotate → world tilts + balls
  roll, volume → Bobo jumps big/small. A web page can't catch real Back/Home/volume, so the
  parent panel has demo buttons (and Esc / ↑ / ↓ keys). Flutter will wire the real buttons.
- Rooms: Cinema (parent-added videos, sample fish show otherwise), Bubbles, Farm, Music,
  Peekaboo (family photos), Feed Bobo, Paint, Mushuk = the 6 CatTalk friends (code ported
  from `~/Projects/cattalk`, same voice knobs and `rate` per character).
- Smart break: in Cinema, every N min Bobo knocks and offers a game or "keep watching".
- Bedtime: after the daily limit → moon, Bobo sleeps, lullaby, screen dims; parent wakes it.
- Parent gate: hold top-right corner 3 s → simple sum. Settings in localStorage
  (`lw-settings`, `lw-photos` downscaled to 320 px). Videos: IndexedDB (see below).
- Mascot Bobo is our own original character. Languages: **Uzbek (default)**, Russian, English (2026-12-13) — picker on splash + parent panel.

## Added 2026-12-13
- **Real voice**: all fixed lines are ElevenLabs clips (voice "Teddy Twinkle" for every language so
  Bobo sounds the same; en/ru eleven_v4, uz eleven_v3) in `voices-<lang>.js` (base64 MP3, key → clip,
  loaded only for the chosen language). Texts: `VO` (en) and `VOL` (uz/ru), UI strings in `T`.
  Build: `cd tools/voice && python3 build.py <lang>` (segment groups per language in build.py). `speak(text)` plays the clip
  if the text is in `VO`, else falls back to the best system voice. New line = new clip: record it,
  cut with ffmpeg (see `tools/voice/`), add to voices.js + VO. ElevenLabs flow UXcUR0ecF3hYKyyfk436.
  Friends' tap-talk (no mic) reuses Bobo clips pitched by each friend's `rate`.
- **Offline**: font self-hosted (`baloo2.woff2`), sw.js precaches every file; parent videos are
  saved in IndexedDB (`lw` / `vids`) so they survive reloads and play offline. Panel shows status.
- **New rooms**: Fireworks (tap the sky), Hide & Seek (friends + family photos pop from holes),
  Horse Hop (chess knight: glowing squares only, eats carrots), Pawn Parade (tap → pawn marches,
  becomes a queen at the top; all 5 → party). 12 doors on the map.

## Hosting
- `index.html` is the app; `voices.js` + `baloo2.woff2` sit beside it. Also published as a claude.ai artifact
  (slug ff5925f6-9f01-407c-9564-eb6df0ff8c16) where the mic is blocked → friends talk on tap.
- GitHub Pages (public repo `usmanjohn/little-world`), where the mic works.
  PWA: **bump `VERSION` in sw.js on every change**. Icon source: `tools/icon.svg`
  (rendered with `qlmanage -t -s 512`).
