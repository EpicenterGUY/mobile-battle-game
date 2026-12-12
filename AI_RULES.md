# METAMORPH — 모든 AI 공통 규칙 (AI_RULES)

이 파일은 특정 AI에 묶이지 않는 프로젝트 규칙이다. Claude, ChatGPT/Codex, Gemini, Copilot, Cursor 등 어떤 AI든 같은 규칙을 따른다. 시작·종료 순서는 [AGENTS.md](./AGENTS.md)에 있다.

- **현재 상태는 여기 없다.** 진행 상황·다음 작업·SHA·CI는 각 프로젝트의 `AI_RESUME.md`(BREACH는 활성 브랜치의 `breach/AI_RESUME.md`)만 믿는다. 이 파일은 바뀌지 않는 규칙만 담는다.
- 아래 1·2·4·6절은 2026-12-10 Claude 이전 때 `CLAUDE.md`에 있던 규칙을 그대로 옮긴 것이다. 3·5절(당시 상태 스냅샷)은 낡아서 뺐다. 원문은 커밋 `0ed0da2`의 `CLAUDE.md`에 남아 있다.

## 1. Product and priorities
- BREACH (breach/): independent 2D side-scrolling hero-action prototype inspired by tactical team shooters. Local AI skirmishes and practice exist; online multiplayer and full FRONTLINE/SURVIVAL rules are planned, not implemented. 70 heroes, real-time combat, terrain/cover, skill variants, role identity, respawn. Desktop and Galaxy Z Fold7 cover/inner layouts matter.
- ORIGIN (metamorph/): independent top-down real-time survival arena, 24-player match design, 40 heroes on current title, QWER, mutation choices, equipment, farming, growth, AI and team/solo play. Keep the projects separate, including tests, controls, persistence and releases.
- Owner's priority: existing hero quality, distinct skill choices and counterplay, responsive input and hit feel, natural animation, readable and original effects, stability and device performance before adding heroes. Freeze new heroes while current quality work remains. Do not use any existing hero (including Reaper, Orbit, Aurora) as the ceiling; preserve strengths but improve every hero where warranted.
- Do not create features merely to increase patch count. Avoid long sequences of test-only changes without using evidence to fix actual defects; do not invent visual defects or alter gameplay to satisfy faulty tests.

## 2. First session / short requests
- "ㄱ", "ㄱㄱ", "다음" mean execute the next actionable development step, not just propose it. Select one primary task and at most one independent secondary task by default; follow explicit owner scope. Report in Korean, briefly.
- Inspect git status, branch, remotes, fetched HEADs and existing local edits. Protect others' work. Read AGENTS.md and the selected project's AI_RESUME.md at the actual working ref, then scoped AGENTS.md and relevant source/test sections. Resolve stale contradictions with actual git ancestry, diff and CI evidence.
- Never force push, overwrite concurrent changes, expose credentials, silently change Pages settings or cross-edit projects. No unverified public merge. If access or execution is absent, clearly state the limitation and provide a reproducible next step; do not claim work was done.
- Locate symbols, final overrides, callers, state ownership and shared dependencies before editing. Use existing tools rather than dumping entire monolithic HTML or history into context. Expand retrieval whenever necessary for correctness. No fabricated results, quota/FPS claims or skipped tests for context savings.
- Use actual code edits, small coherent commits, targeted regression and full relevant gates. Preserve old tests unless an explicit intended behavior change requires a documented delta. Record commit, run ID, tested scope, visual evidence, limitations and next step. Pending CI is not pass. Don't poll the same run repeatedly; perform independent work or end with pending status. No background claims.
- Distinguish (1) code pushed, (2) technical CI, (3) actual visual review, (4) physical device/audio/playtest, (5) public deployment. Each requires its own evidence. Update scoped resume and durable handoff; never erase history or inflate progress.

## 4. BREACH hero quality contract (12 categories)
1. Appearance: unique silhouette, costume, face, armor, weapon, layers, roster scale.
2. Joints: actual hand sockets, shoulders, elbows, wrists, free arm, two-hand grip and stock, all angles, reverse, no inverted or stretched limbs.
3. Motion: idle, forward/backward gait, hips/knees/feet, alternating steps and ground contact, jump/drop/land, attack, reload, cast and interruption; no needless lower-body motion during stationary fire.
4. Weapon/projectile: real muzzle or blade contact, trajectory, timing, range, ammunition, hit and disappearance; no mirrored weapon/shot mismatch.
5. Skills: role, identity, basic/variant/ascended forms, resource loop, combos, practical choices, counterplay and difficulty.
6. FX: silhouette, geometry, rhythm, anticipation/activation/hit/recovery, readable true boundaries, ally/enemy/self distinction, low-quality readability. Avoid merely recolored effects and redundant circles/dashes.
7. Special: summons, riders, transformations, traps, deployables and their terrain/navigation/expiry.
8. Feel/input: hit sound, animation/contact sync, recoil, cancel/recovery and actual PC/touch input.
9. Balance: level 1/5/10, solo/team, gear, variants, mobility, survivability, damage, ultimate charging, AI and terrain. Do not confuse synthetic metrics with win rates.
10. Engineering: regressions, performance, persistence, guides, icons, PWA, compatibility, deployment.
11. Fun: meaningful options, skill expression, resources and punish windows; simple does not mean bland. Replace mechanics if necessary, not just numbers.
12. Cross-hero differentiation: compare similar roles, weapons, skill patterns, ultimate function/visual/sound; preserve common danger/team semantics but not cloned abilities.
Grade S/A/B/C/D or unverified per scoped AGENTS.md. A/B/C/D judgments require evidence; technical success and quality approval independent. Render actual consecutive frames at matched times in both directions, PC and Fold simulations, actual device/audio/long play remain distinct. Respect existing design IDs, input, save compatibility and regression of all impacted shared systems.

## 5. ORIGIN (metamorph/) — where to start
- Current status: `metamorph/AI_RESUME.md` and `metamorph/AGENTS.md` on the actual working ref. Owner currently works on BREACH only; do not touch ORIGIN unless asked.
- Read metamorph/AI_RESUME.md, AGENTS.md, MODULARIZATION_PLAN.md, REWORK_HANDOFF.md and exact source. Use node metamorph/tools/hero-source.cjs <hero>, python metamorph/tools/source_slice.py --all --find <symbol>, and exact --file/--lines. From metamorph/ use pinned Node per AGENTS (22.23.5 for reproducibility), npm ci, npm run build, npm run typecheck, npm run preview; inspect actual workflow for relevant tests. Preserve source/TS counterpart and build bridge when modifying migrated calculations.

## 6. Release and handoff
- Branch-specific tests and code changes only. Keep runtime/version/manual/guide/service worker/release notes consistent when preparing a release. Do not advertise candidate as public. Verify deployment and live assets separately. Maintain rollback SHA and actual release evidence.
- User report: what changed / exact commit / CI and real evidence / limitations / next task. For regular small tasks avoid repeated whole progress tables. Store detailed evidence in repository. Never claim physical Fold, direct listening, long human multiplayer, or public Pages verification unless performed.
- Public links: https://epicenterguy.github.io/mobile-battle-game/breach/ ; https://epicenterguy.github.io/mobile-battle-game/metamorph/ .
