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
  (`lw-settings`, `lw-photos` downscaled to 320 px). Videos are session-only (blob URLs).
- Mascot Bobo is our own original character. UI words are English for now (Uzbek later).

## Hosting
- `index.html` is the whole app. Also published as a claude.ai artifact
  (slug ff5925f6-9f01-407c-9564-eb6df0ff8c16) where the mic is blocked → friends talk on tap.
- GitHub Pages (public repo `usmanjohn/little-world`), where the mic works.
  PWA: **bump `VERSION` in sw.js on every change**. Icon source: `tools/icon.svg`
  (rendered with `qlmanage -t -s 512`).
