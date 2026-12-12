# MetaMorph Breach — AI-independent handoff

This is a portable starting point for any coding assistant, including Claude Code and Codex. The repository is the source of truth; no prior chat or proprietary memory is required. Do not paste tokens or account credentials into prompts or files.

## First session

1. Inspect local status, current branch, remote main, and active work. Protect uncommitted changes. Never force-push or overwrite another agent's work.
2. Read [AI_RESUME.md](AI_RESUME.md) first, then [DEV_START.md](DEV_START.md), [AGENTS.md](AGENTS.md) and only the latest relevant section of [REWORK_HANDOFF.md](REWORK_HANDOFF.md). Resolve any historical/current contradiction using the actual latest commit and evidence.
3. Verify actual GitHub Actions and Pages results for the intended commit. A recorded test claim or an uploaded artifact is not itself release approval.
4. Use the repository's tools to find full relevant functions, callers, final overrides, shared dependencies and target-specific tests. Read original source when editing; do not use compressed excerpts as a substitute.
5. Keep every existing quality requirement. Preserve strengths and identity; change skill design only where justified. Include previously reworked characters in relevant regression tests.
6. Commit small coherent changes, preserve raw evidence, update in-game release notes and handoff, and report unverified items. Publish only after the existing release gate is met.

## Portable tooling

- Python and Node plus the repository's pinned browser dependencies for local checks. Follow DEV_START and the actual workflow files.
- Authenticated GitHub CLI for the read-only CI tools; no credential sharing. If the environment lacks gh, use its authorized GitHub connector instead.
- `ci_status.py`: one named run and exact SHA, optional bounded watch. Avoid repeated agent-level polling.
- `ci_release_pair.py`: explicit release and Pages run IDs, validated against this repository's workflow identities.
- `ci_artifacts.py`: expected artifact metadata with provenance, missing or expired states. Inspect selected original evidence for actual test claims.
- `batch_prepare.py`, `symbol_nav.py`, `source_packet.py`: compact navigation and test planning, not an authoritative call graph.
- `work_session.py snapshot` then `batch_draft.py`: review-only handoff and release note draft. No automatic approval or publishing.

## Migration acceptance

Before switching the primary assistant, compare a small, bounded task against the same baseline on a separate candidate branch. Confirm source changes, required tests, prior regressions, visual examples, manual limitations and handoff accuracy. Compare equivalent work only; record actual tool usage and elapsed time separately from account quota. Do not require identical model output.

B300 is the historical starting point for this migration preparation; always use the latest AI_RESUME for actual roster order and next tasks. Preserve the new-hero freeze and all 12 quality categories unless the owner explicitly changes them. The final goal is a playable game and an evidence-backed portfolio showing design, development, AI collaboration, and quality management.

## AI별 연결 방법 (2026-12-12 추가)

모든 AI는 같은 파일을 읽는다: 루트 [AGENTS.md](../AGENTS.md) → [AI_RULES.md](../AI_RULES.md) → 활성 브랜치의 [AI_RESUME.md](./AI_RESUME.md).

| AI | 자동으로 읽는 파일 | 할 일 |
|---|---|---|
| Claude Code / claude.ai(저장소 연결) | `CLAUDE.md` → AGENTS·AI_RULES | 저장소 연결 후 "ㄱ" |
| ChatGPT Codex | `AGENTS.md` | 저장소 연결 후 "ㄱ" |
| Gemini CLI / Jules | `GEMINI.md`, `AGENTS.md` | 저장소 연결 후 "ㄱ" |
| GitHub Copilot | `.github/copilot-instructions.md`, `AGENTS.md` | 저장소 연결 후 "ㄱ" |
| Cursor 등 기타 | `AGENTS.md` | 저장소 연결 후 "ㄱ" |
| 저장소 접근 없는 채팅(웹 ChatGPT·Gemini 등) | 없음 | 아래 프롬프트를 붙여 넣고, 필요한 파일 내용을 직접 붙여 넣는다 |

### 저장소 접근 없는 채팅용 시작 프롬프트

```
너는 METAMORPH : BREACH(github.com/EpicenterGUY/mobile-battle-game, breach/ 폴더) 개발을 이어받는다.
규칙: 저장소가 유일한 기준이다. 신규 영웅 금지, 기존 영웅 품질 우선, 강제 push·검증 안 된 공개 금지,
코드 push/CI/육안/실기기/공개는 각각 따로 증명해야 하고 안 한 것은 했다고 하지 않는다.
먼저 아래에 붙인 AGENTS.md, AI_RULES.md, 활성 브랜치 breach/AI_RESUME.md 맨 위 절을 읽고
다음 작업 하나를 제안해. 코드를 바꾸면 끝에 AI_RESUME.md 맨 위에 넣을 새 절(한 일/SHA/CI/미확인/다음)을 써 줘.
보고는 한국어, 반말, 짧게.
[여기에 파일 내용 붙여 넣기]
```

### AI를 바꿀 때 체크
1. 이전 AI가 끝내기 전에 활성 브랜치 `AI_RESUME.md` 맨 위 절을 썼는지 확인한다.
2. 안 썼으면 새 AI에게 "활성 브랜치의 카드에 없는 커밋부터 검증하고 기록해"라고 시킨다(AGENTS.md 시작 순서 3번).
3. 동시에 두 AI가 같은 브랜치에 push하지 않는다. 병행하려면 브랜치를 나눈다.
