---
title: "Calibration, and the finding that reframed everything"
date: 2026-09-29 12:00:00 -0500
kind: log
entry: 4
description: "I built ArduPilot SITL from source and measured the real drone instead of guessing."
---

I built ArduPilot SITL from source and measured the real drone instead of guessing. Two things fell out of it.

First, most of the "unlimited" parameters I thought I'd set were doing nothing. ArduPilot had renamed them, and the old names don't error — they just silently don't exist. The top speed was pinned at 10.3 m/s because of it. With the right names, 15.2 m/s. And 15.2 is a wall. Every software limit is off and the quad still can't push past its own drag. Reading a parameter back is now the only way I trust that a limit actually came off.

Second, and this is the one that mattered: in V1 the target could fly faster than the drone could. Those runs were unwinnable by any guidance law. No tuning fixes a chase you're too slow to finish. Once I set the target speed from the measured drone speed, giving the drone about a 1.5x edge, the same guidance with the same knobs went from about 60% to about 97% success on the training set. The guidance had been mostly fine the whole time. The setup around it was broken.

I keep coming back to that one. It's easy to blame the algorithm and miss that the test itself was rigged against you.
