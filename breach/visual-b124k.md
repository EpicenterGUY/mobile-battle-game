# B124k — Layers & Ultimates

- Remove duplicate front ponytail/braid; render one curved rear hair mass with continuous width through yaw. Hoods no longer get an extra detached rear hair layer.
- Helmet crests and halo now have one persistent crown pass; free arm depth uses the existing extension/depth rule instead of always drawing rear; enlarge inset head occlusion and raise HUD 5px.
- 64 distinct authored caster-local ultimate profiles: 15 motif categories, repetition/orientation/cadence; bounded existing followArt event, no extra hitbox, damage, or camera effect. The original skill-specific field/attack effects remain unchanged.
- B124k build tag and v250 offline cache.
- JS compile passed; mock canvas: 1,920 head cases, 768 actor renders, 512 ultimate FX cases. Actual skill(a,2) calls: 64/64 generated exactly one new cue. Damage function unchanged. Pixel-level browser/device and audio QA not performed.
- Next: per-character strengths, weaknesses and practical combos; then full roster combat balance and PC/mobile optimization. Six new heroes remain deferred.
