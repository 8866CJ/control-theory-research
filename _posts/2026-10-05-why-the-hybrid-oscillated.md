---
title: "Why the hybrid oscillated"
date: 2026-10-05 12:00:00 -0500
kind: log
entry: 8
description: "On October 1 I thought the camera was driving the oscillation, because the camera was the most realistic part of the sim."
---

On October 1 I thought the camera was driving the oscillation, because the camera was the most realistic part of the sim. The data said no, on two counts.

First, the PN phase wasn't even running. My retuned switch radii overlapped — the terminal radius was bigger than the PN radius — so the drone jumped from launch straight to the camera phase and skipped midcourse entirely. One run log showed 65 ticks of launch, 299 of terminal, and 6 of PN. So "hybrid versus PN" had really been "launch plus camera versus PN." I clamped the terminal radius below the PN radius so that can't happen again.

Second, I ran an ablation: remove one sensor flaw at a time and see what recovers. Stripping every camera flaw — angle noise, latency, dropped frames, frame rate, box-size noise — only bought about 10 points of first-pass success. Removing the noise on the 3D ground track alone recovered the whole gap. The ground track drives the phase switching, the reacquire law, and the yaw command, so noise there poisons the entire run, including the decision of when to hand off to the camera. The camera was mostly innocent. I'd been blaming the wrong sensor.

I also built tooling so I never have to argue about this from a hunch again: four camera quality levels and a compare-sensors script that runs the full ablation in seconds.


## Where it stands

PN is the benchmark. The hybrid has to beat it, and right now it doesn't.

The open question is a control one. The drone never slows down on final approach, because a closing-speed floor keeps the command high. At 10 Hz that's about 0.8 m per control step, and a 1 m goal is barely wider than one step, so landing inside it is close to a coin flip. I think scaling the close-speed floor and the lead time with range is the fix — fly the last couple of meters slow enough to actually steer. I haven't tested it yet. That's the next thing.

Next semester the camera stays simulated, and then I want to train a YOLO model on a simulated 3D world and drop it in where my stand-in camera sits now. That's when the vision hypothesis gets tested against a real detector instead of my model of one.
