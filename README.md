<div align="center">

# 🌱 BloomPath
### Adaptive Learning for Every Mind

**An offline-first, single-file web app teaching real Grade 1–10 Maths & Science to students with intellectual disabilities — at their own pace, not their grade's pace.**

[![Made with HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)](index.html)
[![Made with CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)](index.html)
[![Vanilla JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)](index.html)
[![Offline First](https://img.shields.io/badge/Offline-First-2ea44f?style=flat)](sw.js)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-blueviolet?style=flat)](index.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat)](LICENSE)

</div>

---

## Why BloomPath

Students with intellectual disabilities are usually placed in **age-appropriate grades** for social inclusion, but their actual readiness in a subject like Maths or Science can be years behind or ahead on any given topic. Most ed-tech either:

- locks them to their chronological grade and causes frustration/overload, **or**
- restricts them to basic life-skills apps with no real academic content.

**BloomPath does neither.** It diagnoses the learner's real starting point *per topic*, quietly steps back to foundational prerequisites when needed, and teaches the **standard NCERT-aligned Grade 1–10 Maths & Science curriculum** through narrated animated lessons, visual explorers, and games — entirely offline, in a single HTML file, with no servers, no accounts required, and no generative AI (predictable, hand-authored content only).

Built as a CSE Mini Project at **CMRIT**, aligned with **UN SDG 4 — Quality Education**.

## ✨ Features

| | |
|---|---|
| 🎯 **Diagnostic Placement** | Per-topic quick-check finds the learner's real starting level and steps back along the prerequisite chain when gaps are found |
| 📚 **Full Grade 1–10 Curriculum** | 10 Maths topics + 10 Science topics, each grade-banded and NCERT-aligned |
| 🎬 **Animated Lesson Player** | Canvas-drawn scenes with a tutor character, pointing/highlight cues, step-by-step equation reveals, number lines, ten-frames, array grids |
| 🧩 **Errorless Re-Teach Loop** | Repeated mistakes trigger a simplified worked example instead of a failure state — never punitive |
| 🎮 **3 Learning Games** | Balloon Pop · Feed the Panda · Treasure Climb — all sharing one adaptive difficulty engine |
| 🎨 **Custom Vector Art Library** | 30+ hand-drawn canvas icons (apples, flasks, DNA, magnets, clocks…) so visuals look identical on every OS — no emoji font inconsistency |
| ♿ **Accessibility Panel** | Text scaling, high-contrast mode, OpenDyslexic font, adjustable speech rate, Calm Mode (reduced motion) |
| 🗣️ **Offline Narration** | Browser-native Web Speech API reads every lesson aloud — no cloud TTS, no API keys |
| 👩‍🏫 **Role-Based Portals** | Student, Teacher, and Principal views with live progress dashboards and one-click CSV export |
| 👤 **Guest Mode** | Try the full app instantly with zero sign-up |
| 📴 **Installable & Offline** | Service-worker cache means it keeps working with no internet after first load |

## 📸 Screenshots

<table>
<tr>
<td align="center"><img src="assets/screenshots/student-learning-path.jpg" width="320"/><br/><sub><b>Student Learning Path</b> — grade strip, mascot guide, diagnostic quick-check</sub></td>
<td align="center"><img src="assets/screenshots/lesson-player.jpg" width="320"/><br/><sub><b>Animated Lesson Player</b> — narrated, step-by-step Canvas scenes</sub></td>
<td align="center"><img src="assets/screenshots/teacher-dashboard.jpg" width="320"/><br/><sub><b>Teacher Dashboard</b> — live accuracy, mastery, and CSV export</sub></td>
</tr>
</table>

## 🚀 Quick Start

BloomPath is a pure client-side app — no build step, no `npm install`.

```powershell
git clone https://github.com/Sriram-Bhaskara/BloomPath.git
cd BloomPath
python -m http.server 8000
# open http://localhost:8000
```

> **Note:** Serve it over `http://localhost` rather than opening `index.html` directly via `file://` — the Web Speech API (narration) is blocked under the `file://` protocol in most browsers.

Or just double-click **`start.bat`** on Windows — it starts the server and opens your browser automatically.

## 🖥️ Tech Stack

- **HTML5 + CSS3 + Vanilla JavaScript** — single self-contained `index.html`, no frameworks, no bundler
- **Canvas 2D API** — animated lesson player, tutor character, custom vector art library
- **Inline SVG** — the three reinforcement games
- **Web Speech API** — offline text-to-speech narration
- **Web Audio API** — synthesized feedback chimes (no audio files)
- **localStorage** — all learner progress stays on-device; nothing is sent to a server
- **Service Worker** (`sw.js`) — cache-first offline support

## 📁 Project Structure

```
BloomPath/
├── index.html              # The entire app — markup, styles, and logic
├── sw.js                   # Offline service worker (cache-first)
├── start.bat / stop.bat    # One-click local server launcher (Windows)
├── scripts/                # Optional companion tooling (not part of the app)
│   ├── generate_video.py   # Runway ML API client for mood-trailer clips
│   └── generate_lessons.bat
├── AGENTS.md                # Project conventions for AI coding agents
└── LICENSE
```

## 🧑‍🤝‍🧑 Team

| Name | USN |
|---|---|
| **Sriram Bhaskara** | 1CR25CS187 |
| **Vidith Raghavendra Rao** | 1CR25CS209 |
| **Vishal M** | 1CR25CS212 |

**Mentor:** Ms. Dhivya Kalaiselvan, Assistant Professor, Dept. of CSE, CMRIT
Department of Computer Science and Engineering, **CMR Institute of Technology, Bengaluru**

## 🗺️ Roadmap

- [ ] Full worked-example coverage across every Grade 1–10 sub-topic
- [ ] Regional language narration (Kannada, Hindi, Tamil)
- [ ] Installable PWA manifest for one-click home-screen install
- [ ] Optional multi-device progress sync for classrooms

## 📄 License

Released under the [MIT License](LICENSE) — free to use, modify, and share with attribution.

---

<div align="center">
<sub>Built with care for students who deserve to learn at their own pace. 🌱</sub>
</div>
