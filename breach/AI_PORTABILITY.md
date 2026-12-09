# MetaMorph Breach — AI-independent handoff

This is a portable starting point for any coding assistant, including Claude Code and Codex. The repository is the source of truth; no prior chat or proprietary memory is required. Do not paste tokens or account credentials into prompts or files.

## First session

1. Inspect local status, current branch, remote main, and active work. Protect uncommitted changes. Never force-push or overwrite another agent's work.
2. Start with [AI_RESUME.md](AI_RESUME.md) and the root [retrieval policy](../AGENTS.md). Consult only the relevant [quality rules](AGENTS.md), [tool instructions](DEV_START.md), and latest relevant [handoff section](REWORK_HANDOFF.md); do not load the full historical archive by default. Resolve contradictions using the actual latest commit and evidence. Preserve all required source, dependencies, tests and visual evidence.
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
