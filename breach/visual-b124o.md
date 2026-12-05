# B124o — Precision layers

- Main arm, weapon and grip drawn in one depth unit rather than split across the head. Idle and moving non-attack poses render the head last, covering weapons with the actual head silhouette. Active foreground attacks retain their foreground ordering. Rear depth rules preserved.
- Forge powered helmet replaces rather than duplicates the ordinary head; its armored main arm replaces the underlying main-arm render. Inertia rear handlebar hand moved into rear limb pass; neck attachment and idle head order synchronized. Tessen fan local axis mirrored consistently with rig. Bare-head rear shell uses individual jaw/chin profile.
- Mock canvas checks: 4,032 actor state/direction cases (1,530 idle-head-last, 2,502 active; 9 forge helmet cases), 10,035 ordering assertions. Existing grip test: 2,304 cases, 1,212 linked grips, one arm and grip per linked unit, max coordinate gap 0. Damage function unchanged. No physical device or pixel-level visual confirmation.
- Offline cache v254. Next: second signature synergy pass and growth balance review.
