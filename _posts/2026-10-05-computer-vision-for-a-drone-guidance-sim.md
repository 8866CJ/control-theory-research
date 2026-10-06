---
title: "Computer Vision for a Drone Guidance Sim"
date: 2026-10-05 14:00:00 -0500
kind: essay
description: "Most of my drone project is about a drone chasing a moving point."
---

Most of my drone project is about a drone chasing a moving point. The camera only matters for the last few meters. This post covers that part: the camera model, the question I wanted the camera to answer, and what the sensor tests showed.

## The goal

The drone has to get within 1 m of a target that keeps moving. The target starts a fair distance away. The drone uses a hybrid system. Launch and the middle phase use proportional navigation (PN), and the final stretch uses image-based visual servoing (IBVS), which steers off what the camera sees.

## The camera model

The simulated camera does not report range. It only reports the bearing angle to the target and the size of the target's box in the frame.

At first that looked like a problem. Then I realized it is the reason PN works well with a camera. PN only needs to know how fast the line of sight is turning. It never needs the distance.

I also kept the camera interface shaped like a real object detector. It gives a pixel position and a box size. That means a trained YOLO model can replace the simulated camera later without rewriting the guidance code.

## Two feeds on purpose

I split the target data into two feeds.

The launch and PN phases read the ground-truth target position. That position is gated by whether the target is in frame, so it acts like a stand-in for a recognition node.

The terminal phase reads only the camera model. It gets bearing angles and box size, with angle noise, latency, dropped frames, and a detector that runs slower than the control loop.

I did this so the terminal phase has to work with what a detector would really give. A detector does not hand over perfect positions, so the sim should not either.

## The hypothesis

The question I'm testing is whether onboard vision guides better than ground information alone. The ground information here is a simulated radar-style sensor. Its error grows with range, it updates more slowly, and it has delay.

There are two groups:

- **Control:** the ground sensor for the whole flight.
- **Vision:** the same ground data for launch and PN, then the onboard camera with IBVS for the last 5 to 10 m.

The main measure is first-pass success within 1 m. My goal is 80% first-pass success and a median time under 30 s.

## The ablation

I thought the camera was causing the oscillation in the hybrid. It was the most realistic part of the sim, so it seemed like the obvious suspect.

The ablation said no. On 40 test scenarios, I removed every camera flaw: angle noise, latency, dropped frames, frame rate, and box-size noise. That only bought about 10 points of first-pass success.

Then I removed the noise on the 3D ground track alone. That recovered the whole gap.

Tracker position noise is the biggest contributor. Cue noise is second. The 3D track drives the phase switch, the reacquire law, and the yaw command. So noise there poisons the whole run, including the decision of when to hand off to the camera.

So the camera was mostly innocent. The real problem is the ground track.

## Tooling

I built four camera quality levels: real, ideal, ideal camera only, and ideal 3D only. I also wrote a compare-sensors script that runs the full ablation in seconds. That made it easy to rerun the test after every change.

## What's next

Next semester the camera stays simulated. Later I want to train a YOLO model on a simulated 3D world and plug it in where the simulated camera sits now. That will test the vision side with a real detector instead of my stand-in.
