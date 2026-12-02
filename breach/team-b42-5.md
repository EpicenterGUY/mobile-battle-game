# B42.5 · Frontline and team AI

- Public capture-state role assignment every 0.75s, persistent role bias, one siege attacker if eligible, C garrison when possible, remaining bots distributed across objectives. Wounded allies prioritized for peel, moderate focus on low-health visible enemies, emergency withdrawal, 0.8s retreat-route commitment. Vesper may place relay toward injured allies. Air route retained for jumps/drops; foundry hazard avoidance and contested label.
- No base damage, cooldown, movement speed or core rules changed. AI weights and timing are initial design choices. Online engine not modified.

## Verification
- 42 targeted assertions, 27 heroes covered across 3 frontline games, each 45s. Same initial seed and start positions; different decisions change random call order. Occupied/contested = sum of 1-second snapshots, not unique events. No human/device or long match balance validation.

| Arena | Owned snapshots pre→post | Contested snapshots pre→post | Ownership changes pre→post | Deaths pre→post | Core HP pre→post | Support pre→post |
|---|---:|---:|---:|---:|---|---:|
| yard | 77→57 | 8→11 | 8→6 | 8→9 | 1000/942→998/1000 | 106→66 |
| foundry | 53→96 | 19→9 | 10→5 | 11→6 | 972/1000→761/1000 | 103→59 |
| spire | 67→81 | 19→9 | 8→11 | 6→5 | 1000/980→944/987 | 970→304 |

- 16200 pre + 16200 post ticks; 3600 additional mass/team/survival ticks. Mock DOM only.
- Next B43.1: three new operatives (28–30), then roster-wide validation. Remaining mobile visuals, floor clipping and control feel need real device validation.
