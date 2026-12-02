# B42.4 · Combo and mobile input

- Touch skill aim/direction captured independently at pointerdown. Manual fire drag is not redirected; auto skill selection uses per-slot range and visible, alive, unprotected targets. Tap fire aim retained until actual fire or short expiration. No automatic movement toward a target.
- Short bounded queue (up to 3 distinct actions; at most 0.36 s). Auxiliary skill accepts near-ready action/dash/knock/cooldown within limits; no long cooldown reservation. Landing jump buffer 0.14 s, drop cancels. Clear all snapshots on lifecycle reset. Dash slash uses cast angle for follow-through.
- No change to base damage, cooldown durations, or weapon stats. Aim selection and input timing intentionally change. Per-slot range hints are initial heuristics, not hitbox changes.

## Verification
- 5656 assertions, 108 direct skill/auxiliary executions, 4860 player loop ticks across all 27 operatives. Mock DOM; not physical multi-touch/device/browser testing. Online mode not changed.
