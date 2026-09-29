---
title: "V2, and the bug that explained V1"
date: 2026-09-28 12:00:00 -0500
kind: log
entry: 3
description: "I started V2 in a clean folder and left V1 untouched so I could still compare."
---

I started V2 in a clean folder and left V1 untouched so I could still compare. Before writing new guidance I compared five methods: pure pursuit, proportional navigation, image-based visual servoing, a predicted intercept point, and a phased hybrid. The hybrid won, because it lets each stage of the flight use the method that fits it instead of forcing one law across the whole run.

Then I went back through the V1 logs and found the real reason the drone "wouldn't launch." The field of view had been set to 140 degrees. The target spawner places the goal using the FOV, and past about 128 degrees that math blows up, so the target was landing 580 to 780 m away. That's far past the camera's range. The drone never saw the target, so it sent zero velocity and sat there. It was never a physics problem. It was a spawn problem wearing a physics costume.

I also found a telemetry bug while rebuilding the plumbing. V1 asked for one message type at a time, and the read function throws away every message that isn't the one you asked for. So reading position discarded the attitude sitting in the buffer, and the guidance flew on stale data. V2 drains the whole socket once per loop and reads everything from there.
