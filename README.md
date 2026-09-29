# Moving-Goal Guidance

A control theory and simulation research project by Colby Johnson. A multirotor has to fly to a moving goal point and get within 1 m of it. ArduPilot SITL handles the physics. The guidance is mine.

## Guidance

A phased hybrid with four forward-only states:

| Phase | Method |
|---|---|
| LAUNCH | Fly at a rough solved meeting point |
| PN midcourse | Proportional navigation, velocity form (guided mode takes velocity commands) |
| Terminal | Bearing-only homing (IBVS), no world position |
| Lost | Keep flying the last command and fade it out |

The build log lives in `_posts/`, one dated file per entry.
