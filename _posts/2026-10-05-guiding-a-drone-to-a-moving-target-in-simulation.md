---
title: "Guiding a Drone to a Moving Target in Simulation"
date: 2026-10-05 13:00:00 -0500
kind: essay
description: "I built a simulation where a multirotor has to fly to a moving goal point and get within 1 m of it."
---

I built a simulation where a multirotor has to fly to a moving goal point and get within 1 m of it. ArduPilot SITL handles the physics, so the quad has real limits. My part is the guidance, which is the logic that decides where the drone goes next. This post covers how that logic changed, what broke, and what I still haven't figured out.

## Version 1

The first loop was proportional pursuit plus a PID on range. It aimed at a predicted lead point. It didn't fly well. I tried a few fixes:

- A longer lead time
- Scaling the lead down close to the target so it wouldn't overshoot
- Dropping speed inside 20 m for tighter turns
- A coast behavior to keep momentum when the target dropped out of view

None of them fixed it. Later I figured out that most of the problem wasn't the guidance. It was the setup around it.

## Picking a Method

Before rebuilding, I compared five options:

- Pure pursuit
- Proportional navigation (PN)
- Image-based visual servoing (IBVS)
- A predicted intercept point
- A phased hybrid

The phased hybrid got picked. The idea is to use a different method for each stage of the flight, so the drone isn't forced to use one method for the whole trip.

## The Hybrid

The hybrid has four states. Phases only move forward. That way noise can't bounce the drone back into an earlier phase.

### LAUNCH

The drone solves a rough meeting point and flies at it. This gets it off the ground and close to the target fast.

### PN Midcourse

This phase uses proportional navigation, written in velocity form. I used velocity because guided mode takes velocity commands, not acceleration.

### Terminal

This is bearing-only homing, which is the IBVS part. The drone doesn't use the target's world position here.

### Lost

If the target drops out, the drone keeps flying the last command and fades it out. In V1 it stopped dead instead. That made it drift past the point, then come back. Stopping was the wrong call.

## Tuning and Scoring

I made a scenario bank with train, test, and edge cases. An auto-tuner searches the knobs. A scorer grades each run on hit, time, overshoot, oscillation, understeer, and smoothness.

The weights are in strict priority order, not blended together. A miss costs more than the worst time. Time costs more than the worst roughness. So a rough hit always beats a smooth miss. A smooth miss is still a failed run, and I wanted the scorer to say so.

## The Biggest Finding

In V1, the target could fly faster than the drone. In those runs, no guidance law could win. No amount of tuning would fix that.

I set the target speed from the measured drone speed, giving the drone about a 1.5x advantage. Then the same guidance with the same knobs went from about 60% to about 97% success on the training set. The guidance was mostly fine. The setup was broken.

The drone's top speed is about 15.2 m/s. That comes from the simulated quad's physics, not from a setting I can change in software.

## The Three-Mode Test

I ran pursuit, PN, and the hybrid on real SITL. All three reached 1 m inside the time limit. So raw success didn't tell them apart.

PN was the fastest, and it had the best first-pass rate. The hybrid didn't beat it that round. So my guess that the hybrid wins isn't supported yet.

## Why the Hybrid Was Oscillating

There were two causes. Neither was obvious.

1. **The PN phase wasn't running.** My retuned switch radii overlapped. The terminal radius was bigger than the PN radius, so runs jumped from LAUNCH straight to IBVS and skipped midcourse. I fixed it by clamping the terminal radius below the PN radius.

2. **The drone never slowed down on approach.** A closing-speed floor kept the command high. At 10 Hz, that's about 0.8 m per control step. A 1 m goal is barely bigger than one step, so landing inside it is close to a coin flip.

## Where It Stands

PN is the benchmark right now. The hybrid has to beat it.

The open control question is whether the terminal close-speed floor and the lead time should scale with range. If they did, the last couple of meters would be flown slowly enough to steer into the 1 m goal. I think that's the main thing between the hybrid and beating plain PN. I haven't tested it yet.
