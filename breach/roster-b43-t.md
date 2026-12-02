# B43.T · Rampart

- Offline roster 34. Rampart: tower shield melee tank, 242 HP / speed 292. Self absorb shields and bounded ally damage transfer after normal ward/mitigation. Transfer selects only one guardian, does not recurse, respects line of sight, per-hit/total cap, 20% HP floor, and credits actual damage once. Shield refresh uses larger amount rather than addition. Resolve gained from actual absorption and transferred HP loss. E and Q replace active contract; alternative S1 switches X to escape. Distinct armory and FX, shared heavy body rig adapted.
- 1879 assertions, 8 skill branches, 48 pose cases, 1440 targeted simulation ticks, 23490 mock Canvas calls, 16200 frontline ticks. Transfer/HP floor/budget/LOS/expiry/multiple guardian and accounting checks.
- AI samples: [{"ar":"yard","kills":0,"deaths":0,"damage":196,"taken":341,"blocked":0},{"ar":"foundry","kills":0,"deaths":0,"damage":286,"taken":409,"blocked":0},{"ar":"spire","kills":0,"deaths":0,"damage":349,"taken":369,"blocked":0}]. Initial balance, not human-device tested. No online roster change (21). Next B43.3 integrated balance.

## AI escort follow-up

AI now follows threatened allies within 440, activates E preemptively within link range, and avoids breaking the active contract by unnecessary forward dash. 16200 additional ticks in same three initial seeded frontline setups: [{"ar":"yard","kills":1,"deaths":0,"damage":171,"taken":361,"blocked":21},{"ar":"foundry","kills":0,"deaths":0,"damage":194,"taken":387,"blocked":4},{"ar":"spire","kills":0,"deaths":0,"damage":349,"taken":369,"blocked":0}]. Targeted AI contract then actual incoming hit recorded 7.86 blocked damage. Sample does not establish balance.
