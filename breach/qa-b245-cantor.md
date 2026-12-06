# B245 — CANTOR individual QA

## Changes
- Smooth free-hand yaw including zero; differentiated cast gestures, existing common reach limiter retained.
- Stronger basic sound-wave core and tip; existing firing and damage unchanged.
- Distinct attack/support/mixed art, auxiliary heal/speed and note-consumption feedback; beat gain and recent-note indicators.
- Group same-cast ultimate waves, show next stage and count, prioritize ultimate FX. Existing pulse timing and numerical effects unchanged.

## Verification
- 16 isolated beat/note assertions (including cooldown, cap, expiration, combinations and snapshots).
- 100 sampled hand coordinates (5 yaw × 4 casts × 5 progress), 3 interruption bypass assertions.
- 7 static connection checks, 1 full inline JS parse: total 127. Service worker parse passed separately.
- Main file, tactical manual and cache build updated to B245.

## Not verified
Actual browser rendering, instrument grip and weapon/arm layering across continuous motion, mobile/PC input, sound, effect visibility and trails, whole-roster regression, live balance, deployment. No claims of full visual or playtest clearance.
