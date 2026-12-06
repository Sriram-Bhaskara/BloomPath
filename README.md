# BloomPath - Adaptive Learning for Every Mind

## Project Overview
BloomPath is a responsive, single-file web application designed to teach school Mathematics to **students with intellectual disabilities**. It is a CSE Mini Project at CMRIT, CSE Department, aligned with **SDG 4 (Quality Education)**.

**Tagline:** "Existing tools teach skills. BloomPath teaches the syllabus, starting from wherever the child actually is."

## Team
- Sriram Bhaskara (1CR25CS187)
- Vidith Raghavendra Rao (1CR25CS209)
- Vishal M (1CR25CS212)
- Mentor: Prof. Dhivya K, CMRIT, CSE Department

## Folder Structure
```
D:\BloomPath\
├── index.html          # The entire app: HTML + CSS + JS inline, single file
├── assets\
│   ├── images\         # Placeholder for lesson images
│   └── media\          # Placeholder for lesson videos/audio
├── start.bat           # Starts a local server and opens Chrome
├── README.md           # This file
└── AGENTS.md           # AI agent instructions
```

BloomPath now ships with role-based login (student / teacher / principal) and
two subjects (Maths & Science), in addition to the original single-subject
diagnostic/lesson/game flow described below.

## How to Run
BloomPath is a client-side website. No server or build step is required.

### Option 1: Direct (simple)
Double-click `D:\BloomPath\index.html` to open in Chrome, Edge, or Firefox.

### Option 2: Local server (recommended — enables Web Speech API)
Some browser features (text-to-speech, Web Audio) are blocked when opening via `file://`. Serve locally instead:

```powershell
cd D:\BloomPath
python -m http.server 8000
# Then open: http://localhost:8000
```

## Features
- **Diagnostic Placement** — 3-question check finds the student's real starting level; steps back to prerequisites if needed
- **Animated Lesson Player** — Data-driven narrated scenes with pointing finger, question/answer boxes, and counting-by-pointing (all 6 topics: Counting, Add & Subtract, Multiply & Divide, Patterns & Variables, Algebra Expressions, Linear Equations)
- **Lesson Celebration** — Confetti burst and "Lesson Complete!" message when a lesson finishes
- **3 Learning Games** — Balloon Pop, Feed the Animal, Treasure Climb (share one learning engine)
- **Basics Re-Teach Loop** — Errorless learning: try again → basics re-teach → worked solution, never show the answer straight away
- **Accessibility Panel** — Text size, high contrast, dyslexia-friendly font, reduce motion, break reminders, audio on/off, slow/normal speech
- **Saved Progress** — Browser localStorage (avatar, nickname, grade, progress, settings)
- **Dashboard** — Per-topic status, stars, accuracy, basics visits, lesson-watched tick, game used
- **Teacher View** — Toggle to teacher/parent view, educator notes (auto-save), export progress to CSV, print-friendly dashboard

## Core Learning Chain
Grade 1 Counting → Grade 2 Add & Subtract → Grade 4 Multiply & Divide → Grade 6 Patterns & Variables → Grade 8 Algebra Expressions → Grade 10 Linear Equations

## Technology
- HTML5, CSS3, Vanilla JavaScript (no frameworks)
- Web Speech API (text-to-speech)
- Web Audio API (sound effects)
- Browser localStorage (progress persistence)
- No LLM by design — rule-based engine for predictable, safe output

## Accessibility (WCAG-inspired)
- Big buttons, high contrast mode, dyslexia-friendly OpenDyslexic font
- Text size scaling, reduce motion, keyboard focus rings
- No timers on student tasks, no flashing, dark-gray text on light backgrounds
- Voice narration on every screen

## Demo Script (3 minutes for review)
1. **Problem** — Grade 10 student can't do linear equations; grade textbook doesn't fit
2. **Diagnostic** — Show placement check, fail on purpose, watch it step back through grades
3. **Animated Lesson** — Play Counting or Linear Equations lesson with pointer + Q&A
4. **Game** — One round of Balloon Pop / Feed Leo / Milo's Climb
5. **Safety Net** — Get 2 wrong → Basics re-teach → worked solution
6. **Dashboard** — Stars, accuracy, "Lesson Watched ✅", teacher notes, CSV export
7. **Accessibility** — Toggle high contrast, reduce motion, text size
