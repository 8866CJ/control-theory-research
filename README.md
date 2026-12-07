# Moving-Goal Guidance

A control theory and simulation research project by Colby Johnson. A multirotor has to fly to a moving goal point and get within 1 m of it. ArduPilot SITL handles the physics. The guidance is mine.

**Site:** https://8866cj.github.io/control-theory-research/ (mirror: https://colbyjohnson.me/control-theory-research/)

## The question

Does guidance from an onboard camera beat guidance from ground-based information alone?

- **Control group:** a simulated ground sensor (radar-style: error grows with range, slower updates, delay) for the whole flight.
- **Vision group:** the same ground data for launch and midcourse, then the onboard camera with image-based visual servoing (IBVS) for the last 5 to 10 m.
- **Main measure:** first-pass success within 1 m. Goal: 80% first-pass success, median time under 30 s.

## Guidance

A phased hybrid with four forward-only states:

| Phase | Method |
|---|---|
| LAUNCH | Fly at a rough solved meeting point |
| PN midcourse | Proportional navigation, velocity form (guided mode takes velocity commands) |
| Terminal | Bearing-only homing (IBVS), no world position |
| Lost | Keep flying the last command and fade it out |

## Where it stands

PN is the benchmark, and the hybrid doesn't beat it yet. The next test scales the terminal closing-speed floor and the lead time with range, so the last couple of meters are flown slowly enough to steer into the 1 m goal.

## Timeline

| Date | Entry |
|---|---|
| 2026-09-10 | Setup: prove the guidance loop with a fake target first |
| 2026-09-17 | Patching V1, and hitting a wall |
| 2026-09-28 | V2, and the FOV spawn bug that explained V1 |
| 2026-09-29 | Calibration: 15.2 m/s top speed; ~60% → ~97% once the chase was winnable |
| 2026-09-30 | Renaming from interceptor language to guidance language |
| 2026-10-01 | Three-mode test: PN fastest, hybrid not ahead |
| 2026-10-03 | Recovery, and the vision reframe |
| 2026-10-05 | Why the hybrid oscillated; sensor ablation; two essays |

## Repo layout

- `_posts/`: the build log entries and essays (Markdown, one file per post)
- `index.html`, `log.html`: home page and log index
- `_layouts/`, `_includes/`, `assets/`: the site (Jekyll, built by GitHub Pages)

The simulation code isn't in this repo yet.

## Adding a post

Add `_posts/YYYY-MM-DD-title.md` with front matter:

```yaml
---
title: "Title"
date: 2026-12-07 12:00:00 -0500
kind: log        # or essay
entry: 9         # log entries only
description: "One sentence for the log list."
---
```

## Mirror on colbyjohnson.me

The site is also served at https://colbyjohnson.me/control-theory-research/ (github.io is blocked on some school networks). A Cloudflare Worker on that path serves a copy of the GitHub Pages build. After pushing a change and waiting for GitHub Pages to finish building:

```
python cloudflare/build.py
cd cloudflare && npx wrangler deploy
```
