# Origin AI_RESUME — A12-L6g release / A13 next

## Current verified baseline
- Repository EpicenterGUY/mobile-battle-game, Origin scope metamorph/ and its own CI only.
- A12-L6g candidate verified at 75288ccaebd8c1cfaafe59331e0636fc377075a0; CI 48124756368 all success, including source/dist Chromium/PWA, 7951 compiled calculation comparisons, reproducible hashes and local Pages subpath rehearsal.
- A12 original 70e81632b5b09340acbc83338da08712ebad038d retained as git ancestor for exact extraction comparisons.
- Latest main observed 0079b14657c86527059f04bf3c9879b0d3ea62aa; candidate changes 67 paths before release metadata, no Breach changes. Main is not yet merged; public Pages settings and live deployment unverified.
- Release proposal: publish compatible classic source via existing Pages setup first; keep actual TS-compiled dist available for validated local builds. Do not change shared Pages deployment without confirming settings and whole-site preservation.
- Source index 619591 chars vs A12 1249377 (50.4% reduction). Context_probe.py measures source retrieval, not actual Codex quota or FPS. Full TS migration is not complete.

## A13 next action
- Target 05–08 오르비스 / 바스티온 / 이그니스 / 네미아. Existing A10–A12 quality evidence is partial, not final approval.
- Audit actual mutation choices, summoning, cover and ally support first; then improve weapon motion/FX and skill identity where evidence warrants. Skill names and mechanics may change. Previous 01–04 regressions remain mandatory.
- Read REWORK_HANDOFF.md A10–A12 and its 12-point quality rubric only as needed, plus exact source slices. Use tools/hero-source.cjs and source_slice.py --all --find. Include TS counterparts and build bridge when touching migrated expressions.
- Important: a1_regression.py exact A12 source reconstruction and pixel equivalence are extraction-only gates; an intentional A13 gameplay/visual change must not be falsely described as equivalent. Keep the archived A12-L6g gate runnable at its verified SHA, and design explicit A13 baseline/expected-delta tests on separate branch; do not weaken old checks silently.
- No new heroes until current quality review, no main force push, no unverified public deploy. Distinguish code/CI/actual visual review/device performance.
- Remaining: latest main release PR CI + review, public deploy confirmation, real device FPS/touch and measured Codex usage; map/AI/combat TS migration is optional subsequent engineering, not a prerequisite to A13 quality.

## Resume workflow
Read this card, scoped AGENTS.md and exact task sources; consult detailed history only when needed. Return bounded metadata and failure evidence. Never skip relevant callers, tests or visual evidence for context savings. 

## A13 baseline candidate
- Main merge confirmed 262435619af9b4a23454f06b9790e58e2d436113 (PR #102), 68 Origin-only paths, no Breach changes. Main CI/Pages live status not yet verified. Actual public runtime remains compatible JS.
- Branch origin/a13-quality-candidate: added controlled actual skill/tick audit for heroes 05–08, every registered slot/variant and base, open/cover. Reports casts, HP effects, ally shield and summon creation, including rejected casts. No gameplay or art change yet; CI evidence required before choosing redesign. Report JSON via workflow artifact.

- A13 first actual redesign: Nemia E mutation 2 (잔영 교차) replaces delayed anchor circle with a connected 2–14-unit line cut, .8 half-width, 0.85 base multiplier, 1.2s slow. Valid connection consumes anchor; blocked/too short/long preserves it. Participant hit grants 18% mobility for 2s. Base mark pulse unchanged; R unchanged. Dedicated directional FX and tooltip/guide updated. CI pending; visual review and A13 full browser parity not claimed. A12 exact gate archived and rerun separately; A13 current source uses existing native gates + targeted delta + Pages smoke. Other 3 heroes still queued.

- A13-1 CI 48192896380 failed at L4b exact registration description comparison (before gameplay tests). Added explicit old/new tuple assertion for Nemia E [7][2][2]; compare whole registration against baseline plus only that exact description delta. Other 999 variants and all related registries remain exact. New CI pending; no gameplay approval.

- A13-1 CI 48196424118 all success. A13-2 Orbis W variant [4][1][2] now has independent 5s basic-only bonus (no generic boost consumed by skills), consumes on first enemy participant basic including kill, marks surviving primary and up to 2 visible line-clear secondary enemies; team observe links and E refund 1s + mobility 12%p/1.5s when linked. Dedicated network line FX, guide, exact second registration delta, targeted 9-condition test added. Candidate CI pending; visual/AI and balance evaluation remain.

- A13-2 CI 48198392910 succeeded. A13-3 Bastion E variant [5][2][2] shares existing structure recovery budget with damaged, live owned wall within 8 and clear path excluding target wall itself: 2 wall HP per allocated recovery unit, remaining pool heals self, base self heal and >=30 ally support unchanged. No resurrection, max HP cap, no lifetime extension. AI uses repair if meaningful wall damage or self need. Dedicated repair link FX with team colors, data/guide/exact description delta, 11 targeted checks. CI pending, visual and real balance unapproved; Ignis next after verification.
