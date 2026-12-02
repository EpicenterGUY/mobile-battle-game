# B43.1 · New operatives

- Anchor, Ricochet, Relaya (offline roster 30), distinct weapon art, cast/impact profiles, skills and all A/B/T branches. Shared rig foundations reused; new movement and body profiles adapted from existing heroes.
- Talon X defensive stance, Vector X rapid alternating fire, Kestrel X aerial reload; no dash. Ricochet retains escape dash, Anchor/Relaya have role-specific support X. Other 24 unchanged.
- Fixed basic() missing success return used by B42.4 buffered fire.
- 4847 assertions, 24 new skill branches, 4320 skill simulation ticks, 144 new pose cases, 85426 mock Canvas calls. Real device/visual/audio and extended balance untested; online lobby remains 21.

## Post-commit AI and portrait smoke test

- 10,800 additional ticks (3 arenas, 30 seconds each, mass/frontline/mass); 9 animated roster portrait calls, 4,458 mock Canvas calls, no nonfinite actor state.
- New heroes' aggregate K/D and damage/support across three appearances: Anchor 2/1, 896 damage, 6 support; Ricochet 0/1, 730 damage, 0 support; Relaya 2/1, 664 damage, 427 support. Ricochet kill conversion is a follow-up balance target; sample too small for a tier judgment.
- Next: B43.2 further roster expansion and role-specific X review, including alternative-mutation mobility availability.
