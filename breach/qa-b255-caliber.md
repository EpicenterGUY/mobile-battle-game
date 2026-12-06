# B255 — Caliber individual review and rolling regression

## Changes
- Caliber (캘리버): explicit basic/SHIFT/E/Q projectile tags; distinct brass silhouettes, twin and impact accents, clipped tails at launch; Q uses one primary launch cue for its simultaneous spread. Pressure gain, ammo recovered by auxiliary or SHIFT recast, and auxiliary speed have separate cues. HUD displays hit-qualified chamber-cycle window and full magazine state. Reduce delayed recoil amplitude from 4.7/.17/1.6 to 3.4/.15/1.0, retaining existing two-hand rig and primary launch frame.
- Existing damage, cooldown, shot counts, projectile speed, pressure cost, recast cost and reload behavior unchanged.
- Rampart regression: exclude currently protected targets from damage-share eligibility/visible link; no change to active damage sharing for eligible targets.
## Skill structure review
- Caliber: basic/SHIFT generate pressure; SHIFT hit enables ammo recast; E spends pressure on knockback or alternate twin shot; Q trades control for concentrated spread; auxiliary refills three rounds and boosts movement. Role is sustained medium-range pressure, distinct from Ricochet's terrain/reflection and Meridian's high-ground marking. E/Q share resource, but control vs burst is a meaningful choice. Watch point-blank simultaneous Q multi-hit and alternate SHIFT rapid pressure accumulation in actual matches; no numerical change without play evidence.
- Rampart: preserve B254 solo fallback and ally protection design; target protection exclusion addressed.
- Lattice: corridor line-of-sight tested; positional support distinct from Relaya.
- Ricochet: reflected tail clamp rechecked; E spread vs Q burst and bank reward remain as in B254.
- Relaya, Meridian, Updraft, Anchor: previous source-level skill assessment retained; not newly retested in this patch. Rotate through subsequent patches.
## Verification
- One inline JS script parsed; 143 isolated assertions with extracted functions and stubs, including Caliber all SHIFT/E/Q variants, counts, damage, explicit tags, pressure once per projectile, ammo and recast gates, Rampart target eligibility, Lattice corridor validity, Ricochet tail, mock Canvas state and 1966 finite geometry numbers. Initial test harness indexed cue payload incorrectly; corrected and rerun.
- Full checklist retained: skill identity/composition/variants/combo/counterplay, balance team+solo, weapon grip/opposite hand/shoulder/elbow/reach/layers, standing/run/backward/jump/reload/360-degree aim, basic timing/impact/projectile origin/range, attack/support/self effects/dash/ultimate readability, summon/riding/transformation where applicable, controls, audio, performance, cache/deployment. Source-level rig and recoil change only, not a live pose test. Caliber has no summon/ride/transform. No full browser/mobile test, animation, input, sound, performance or deployment verification; previous entire roster not rerun.
