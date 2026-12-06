# B253 — Lattice individual review and previous-character regression

## Actual changes
- Lattice: construct with real lifetime and E eligibility; distinguish alternate, blocked/close and valid corridor. E corridor shows rounded ends at its existing half-width. Q groups by cast, displaying next actual stage/radius. Basic projectile, hit, charge, deploy, fallback, heal, ward and speed receive distinct graphics. Reduced-motion path remains supported.
- Relaya: show the existing ward event when a boosted jump actually applies 1.2s ward.
- No damage, cooldown, healing or movement coefficients changed.

## Verification
- Actual inline JavaScript parsed via Function constructor, one script.
- 62 isolated assertions using extracted game functions and stubbed dependencies: Lattice shift variants, E valid/blocked/near/missing/alternate/expired cases, Q group/order/radii/damage, Meridian skill shot tags, Updraft skill variants and separate support radii, Ricochet reflected tail clamp.
- 49 isolated assertions with a mock Canvas and mock support sources: Lattice construct labels, warning stage, finite coordinates, drawing state stack, normal/reduced motion effect dispatch, Relaya preview/consumption/ward cue, Updraft overlapping source consumption.
- Total 111 isolated assertions. Not a full game simulation; no claim that earlier 980 assertions were rerun.

## Continuing policy
Every character batch: review the new target plus recent reworks; rotate older characters through regression review. Keep weapon grip, opposite arm, shoulder/elbow, length, layer order, 360-degree aim, transition/reload, projectile origin, timing/range, attack/support/self effects, dash/ultimate readability, summons and riding if applicable, skill identity, balance, input, sound and performance on the checklist. Document what was actually verified and what remains for live play. Do not mark all characters passed on a partial inspection.

## Remaining
Full live browser/mobile play, animations, weapon grip/layers, audio, readability, performance, balance and deployment unverified.
