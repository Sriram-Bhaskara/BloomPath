# BloomPath - Agent Instructions

## Project Context
BloomPath is a CSE Mini Project — an adaptive learning website for students with intellectual disabilities. It is a **single self-contained HTML file**: `index.html` (HTML + CSS + JS all inline). There is no split css/js build step anymore — this file is the app.

## Key Files
- `D:\BloomPath\index.html` — everything: markup, `<style>`, and `<script>`. Edit it directly.
- `D:\BloomPath\sw.js` — service worker for offline caching (cache-first). Bump `CACHE_VERSION` on any `index.html` change so clients refresh.

## App Structure (inside index.html)
- Role select → Auth (student / teacher / principal) → per-role view
- Sections (by id): `view-role-select`, `view-auth`, `view-engine`, `view-lesson`, `view-game`, `view-teacher`, `view-principal`
- `window.BloomDB` — seeded, localStorage-backed user database with demo accounts
- Two subjects: Maths and Science (`window.SUBJECTS_REF`, `window.createDefaultSubjectState`)
- 3 games: Balloon Pop, Feed the Panda, Treasure Climb

## Coding Conventions
- No comments in code unless asked (project rule)
- Vanilla JavaScript, no frameworks
- CSS custom properties (--vars) for theming
- localStorage keys: `bloompath_users_v2`, `bloompath_session_v2`
- Game progress keys: `bloom_game_best_balloon`, `bloom_game_best_feed`, `bloom_game_best_climb`, `bloom_game_stickers`
- Accessibility controls: audio toggle, speech rate toggle, text scale buttons (see `#access-panel`)

## How to Test
```powershell
cd D:\BloomPath
python -m http.server 8000
# Open http://localhost:8000
```
Do NOT open via `file://` — Web Speech API will be blocked.

## Key Features Implemented
- Role-based login (student / teacher / principal) with seeded demo users
- Multi-subject adaptive engine (Maths & Science), diagnostic placement, basics re-teach loop
- Animated Lesson Player with pointing finger / highlight / Q&A boxes, landing-bounce physics, camera push-in on focus
- Learning games, dashboard, teacher & principal views (both have CSV export)
- Accessibility panel: text size, audio on/off, speech rate, high-contrast toggle, calm-mode (reduce-motion), dyslexia-friendly font (OpenDyslexic)
- SVG character art: `pandaSVG(mood)` for Feed the Panda, `balloonSVG(idx)` for Balloon Pop
- **Canvas actor art library** (`ACTOR_ART` / `drawActorArt`): vector apple, star, heart, cookie, block, coin, flower, basket, balloon, panda, leaf, cloud, sun — looks the same on every OS. Actors use `svg: 'apple'` instead of `emoji: '🍎'`; emoji is still a valid fallback.
- Tutor mascot with four gestures: `point`, `nod`, `cheer` (correct answer), `puzzled` (wrong answer); wired automatically in `runAskAction` and the `answer` action
- End-of-lesson **recap panel** with sticker reward (reads `lesson.recap: string[]`, falls back to scene titles); stickers persist under `bloom_lesson_stickers` (guest writes blocked)
- Garden backdrop (`drawGardenScene`) used in Science lessons, rotated by grade band
- Guest mode: role-select → "Try as Guest" bypasses auth; writes guarded by `currentUserProfile.isGuest`
- Focus rings for keyboard navigation
- **Offline support** via `sw.js` (cache-first service worker, scoped to the origin; only registers under http/https)

## Lesson action types (inside `LESSONS[topic].scenes[i].actions`)
- `say` — narration + karaoke caption. Supports `audioUrl` for pre-recorded voice; falls back to Web Speech, then timed captions.
- `enter` / `move` / `group` — actor entry, movement, group layout
- `tap` / `drag` / `ask` / `answer` — interactive beats
- `count` / `strike` / `sparkle` / `point` (with optional `zoom`) — attention beats
- `text` / `eqStep` — on-screen text and step-by-step equation reveal
- `wait` — pause
- **Visual math (new):**
  - `groupBox` — dashed labelled box around a set of actor `ids`
  - `numberLine` — number line from `min` to `max`, optional `markers: [{value,label,color}]`, optional hop animation (`hopFrom`, `hopTo`)
  - `tenFrame` — fills a 2×5 grid dot-by-dot up to `count`
  - `arrayGrid` — `rows × cols` grid of items (`kind` for vector art, or `emoji`) for multiplication
  - `clearOverlays` — removes active overlays

## What to Avoid
- Do not add LLM/AI generation (rule-based by design, safety requirement)
- Do not add timers on student tasks
- Do not add flashing animations
- Do not re-split index.html back into separate css/js files
- Do not commit unless explicitly asked

## Companion tooling (not part of the app itself)
- `scripts/generate_video.py` — Runway ML API client for generating AI animated lesson clips. Reads `.env` for `RUNWAYML_API_SECRET`, writes mp4s into `assets/media/`.
- `scripts/generate_lessons.bat` — batch-runs 4 ready-prompted clips (counting, add/subtract, multiply, linear equations).
- `scripts/README.md` — usage, prompt tips, credit warning. The in-browser canvas lesson player inside `index.html` is the primary deliverable; Runway clips are for mood/trailer-style cutaways only (AI video can't guarantee mathematical accuracy).
- `start.bat` / `stop.bat` — one-click server launcher / stopper. Uses `python -m http.server 8000` and opens the default browser.

## History
- Prior to 2026-11-27 this project had a split architecture (`index.html` + `css/style.css` + `js/script.js`) with build scripts (`combine.js`/`cleanup.js`) that generated a single-file export. That split version and the build scripts were removed when `index_combined.html` (the actively-developed single-file version) was promoted to `index.html` and became the only app file.
