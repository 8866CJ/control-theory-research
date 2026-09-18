---
title: "Patching V1, and hitting a wall"
date: 2026-09-17 12:00:00 -0500
kind: log
entry: 2
description: "V1 was proportional pursuit plus a PID on range, aiming at a predicted lead point."
---

V1 was proportional pursuit plus a PID on range, aiming at a predicted lead point. It flew badly, so I tried patching it: longer lead time, scaling the lead down close to the target, dropping speed inside 20 m for tighter turns, a coast behavior for when the target left the frame.

None of it worked. The drone barely moved while the target flew off. I thought SITL wasn't responding to velocity commands, and I wrote a diagnostic tool to check. By the end of the day I'd decided patching was the wrong move. The whole guidance stack needed a rebuild, not another knob.

That turned out to be half right. The stack did need a rebuild. But the drone-not-moving problem wasn't the guidance at all, and I didn't find that out until later.
