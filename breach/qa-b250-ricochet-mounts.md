# B250 — Ricochet QA and 70-hero mount suitability review

## Ricochet
- Two-handed rifle: reduced lean, pitch and vertical recoil on the existing ranged motion profile. Retains the shared grip, muzzle alignment and reload safeguards.
- Launch effects, charge marks, reflected impact, angular bounce cue and separate bank dash trail. Tracer clips at each actual segment origin and render interpolation resets at reflection, avoiding trails penetrating the wall. Reflection direction, count, 8% damage decay, resource/cooldown values unchanged.
- Live summary clarifies bank reward and spread. 269 isolated assertions (reflection, trail, canvas stub, syntax); not an actual visual/gameplay run.

## Mount suitability (all 70 roster IDs reviewed by role and existing live code)
- Active mount: inertia (bike; retain, review saddle/handle, jump and Q dismount in browser).
- Active independent pet, first mount candidate: ballast (mechanical guardian; retain independent command and pet HP; new ally-visible remaining time indicator added). Candidate design: optional mount only close to living pet on same ground, no duplication or HP refill, time/HP inherited, dismount on expiry/death; one shared Z context, explicit alternate command required. No mount implementation in B250.
- Other vehicle candidates: kestrel (short glider, air-only, preserve aerial carbine), mantis (short disc-wheel traversal, preserve thrown disc). Both have unused mode definitions, no live activation.
- Optional later animal mount concepts: arclight (light stag, no simultaneous bow charge while changing form), glacier (ice beast, avoid duplicating frost-zone control). Defer until ballast tested.
- Existing non-mount forms: forge (powered exoskeleton), popo (beast transformation; retain transformation rather than riding).
- Independent deployables/spirits remain independent, not saddles: rupture, shade, weaver, mirage, polaris, orbit, aurora, nexus, cantor, vesper, anchor, relaya, lattice, trigon, bloom, morrow, cairn, limen, arcanum, astraea, glyph.
- Other existing identities remain unmounted: tempest, seraph, aegis, volt, ignis, chronos, vantage, graven, talon, reaper, vector, barrage, onyx, ricochet, meridian, updraft, rampart, caliber, tecton, suture, switchback, colossus, halberd, fulcrum, breaknot, splinter, vitalis, pendulum, rivet, parallax, banneret, intercept, escrow, shigure, monolith, sanguis, tessen, baryon, vark, nox, quiver.
- Coverage: 1 active mount + 1 pet + 2 vehicle candidates + 2 animal concepts + 2 existing forms + 21 independent/no-mount + 41 unmounted = 70. Categories are design recommendations, not claims of visual testing or of every listed hero having a summon.
- Found inactive ballastBeast, kestrelGlider, mantisWheel definitions; no b651Enter call for these. Existing active forms and pet mechanics preserved.
- Next mount QA: saddle/rider alignment, legs, grips, opposite-facing attacks, collision/terrain, summon lifetime, ownership and death/respawn, targetability, PC/mobile input, AI, cooldown and damage fairness, low-density effects. Avoid new modes until live tests.
- Pending: actual continuous animation, layered grip, sound, hit feel, performance, live balance and deployment. No new ride mechanics activated in B250.
