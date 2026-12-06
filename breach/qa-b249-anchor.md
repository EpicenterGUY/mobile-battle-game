# B249 — Anchor individual QA
- Two-hand stationary hammer pose constrained by grip distance, head and floor clearance; interrupt guards; revised swing keyframes and heavier arc. Existing rig layering is retained.
- Stake deployment art, expiry timer, line-of-sight HUD, charge marks, E pull cues, winch dash, X shielding, and grouped Q warning with next actual radius and stage count. Q third-stage root and planted bonus retained.
- Live codex corrected for planted vs self Q, wall-blocked E dash, and survival deployment reach.
- Isolated checks: 1926 (162 synthetic idle inputs with rigid grip/clearance checks, interrupted poses, canvas stubs, integration markers, JS syntax); 148 stubbed S1/E/Q branch assertions; total 2074. Final codex and worker separately parsed. No browser or real combat run.
- Pending: full visual motion, grip/layering on actual rendering path, repeated attacks, sound, hit feel, device performance, real combat balance, deployment. Do not claim the entire roster was visually tested. Numeric combat effects and cooldowns intentionally preserved.
