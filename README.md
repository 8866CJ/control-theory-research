# Moving-Goal Guidance

A control theory and simulation research project by Colby Johnson. A multirotor has to fly to a moving goal point and get within 1 m of it. ArduPilot SITL handles the physics. The guidance is mine.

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

The build log lives in `_posts/`, one dated file per entry.
