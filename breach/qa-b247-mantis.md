# B247 — Mantis individual QA

- Different offhand gestures for movement, air, throw, recall, melee counter, burst, ultimate and catch. Main grip socket and common reach unchanged.
- Disc launch, placement, recall, obstruction, and charge feedback; distinct HUD status. Predicted friendly route sampled using the clamped curve and stopped on wall contact. Ultimate nominal orbit dashed; short terrain-clipped blade trail, dedicated startup effect.
- Basic disc art strengthened and tail clipped to launch direction. Redundant generic counter slash removed. Existing damage, collision, cooldown, resources, and B246 edge dash unchanged.
- 600 hand pose samples, 4 interruption checks, 12 catch pose samples, 72 route assertions, 6 connection checks, 1 full inline JS parse = 695. Service worker syntax passed separately.
- Not verified: browser rendering, main grip/layers, continuous motion, ultimate path visual match, sound, trails, performance, live balance or deployment.
