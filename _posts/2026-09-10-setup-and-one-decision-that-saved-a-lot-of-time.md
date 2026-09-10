---
title: "Setup, and one decision that saved a lot of time"
date: 2026-09-10 12:00:00 -0500
kind: log
entry: 1
description: "The project plan treated Mission Planner SITL and Webots as one setup."
---

The project plan treated Mission Planner SITL and Webots as one setup. They aren't. Mission Planner runs ArduPilot with its own built-in physics, and Webots isn't in that loop at all. Wiring Webots in as the physics engine means installing WSL, cloning the ArduPilot source, and launching it a specific way. That's a full day on its own.

So I split it. Prove the guidance loop first with a fake target, add the real camera world later. The pursuit code doesn't care where the target position comes from, so none of it gets thrown away when the swap happens. That call is the reason I had something flying in an afternoon instead of a week.
