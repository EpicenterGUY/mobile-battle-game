# B258 — Glacier, staff/rod motion and rolling regression

## Changes
- Glacier (37) and Astraea (62) use bounded continuous-yaw hand geometry, fixed 28-unit shaft, release-driven thrust/tilt, cast-specific height and distinct support/free-hand movements; launch and rig use the same focus geometry. Popo (64) in human form and Glyph (69) get different basic/SHIFT/E/Q rod pose tracks; Popo beast choreography is retained. No extra attacks or hitboxes.
- Glacier retains the chill-first cooling loop, five rounds, original damage, slow, disarm, cooldown, mutation coefficients and Q pulse schedule. Frost bolt, explosive capsule, piercing capsule, gain, launch, hit, shatter, condense, self-vent and phased ultimate get differentiated art. Q warning has actual stage count and team-dependent boundary color. Origin-clipped projectile trails exclude reflected shots.
- No new mount/summon/transform. Role is area control distinct from Lattice's corridor and Updraft's air control. Counterplay: avoid the second basic on chilled targets, leave sequential Q zones, exploit magazine and cooldown windows.

## Verification
- Inline JS parsed after both commits.
- 6,010 assertions: 2,000 staff geometry combinations × 3 (finite, fixed length, hand reach) and 10 focused regressions (Tecton, Ricochet, Suture, Lattice, Meridian, Rampart).
- 4,588 additional assertions: mock Canvas effects, warning state balance, Q stage/range/damage/time/slow/bonus and lock, Relaya gain/throttle/spend. 90,176 finite numeric drawing arguments, not distinct visual frames.
- 816 rod track assertions: 8 tracks, 101 samples each plus endpoints. All checks isolated, not full game or physical-device test.
- Prior character checks are partial: full previous-roster skill/variant/role, actual hit timing, weapon layers/IK, movement/360 aim, summons/mount/transform, audio, control, performance, actual PvP balance and deployment remain unverified. No assertion about real visual quality beyond authored code.
