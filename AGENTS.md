# Repository AI entry point (모든 AI 공통 시작점)

어떤 AI(Claude, ChatGPT/Codex, Gemini, Copilot, Cursor 등)든 이 파일에서 시작한다. 채팅 기억이나 특정 AI 전용 메모가 아니라 **저장소가 유일한 기준**이다. `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`는 모두 이 파일을 가리키는 안내문일 뿐이다.

## 시작 순서 (BREACH)
1. `git fetch` 후 main의 `breach/AI_RESUME.md` **첫 줄**을 본다. 첫 줄에 활성 작업 브랜치가 적혀 있다(예: `B312 작업은 breach-b312-fx-flat`).
2. 그 **활성 브랜치의** `breach/AI_RESUME.md` 맨 위 절을 읽는다. 이것이 최신 상태·다음 작업·미확인 항목이다. main 쪽 카드는 공개본 기준이라 더 오래됐을 수 있다.
3. 활성 브랜치에 카드에 없는 커밋이 있으면(`git log`로 확인) 그 커밋은 **기록·검증 미완**으로 보고, 검증과 기록부터 한다.
4. 규칙은 [AI_RULES.md](./AI_RULES.md)(공통 규칙·12개 품질 기준), [breach/AGENTS.md](./breach/AGENTS.md)(승인 기준), 명령은 [breach/DEV_START.md](./breach/DEV_START.md)를 따른다. AI 교체 방법은 [breach/AI_PORTABILITY.md](./breach/AI_PORTABILITY.md).

## 끝낼 때 (모든 AI 필수)
- 작업을 멈추기 전에 **활성 브랜치의 `breach/AI_RESUME.md` 맨 위에 새 절**을 쓴다: 한 일 / 코드 커밋 SHA / CI 실행 ID와 결론 / 미확인 / 다음 작업. 커밋하고 push(강제 push 금지)한다.
- 활성 브랜치가 바뀌면(새 B 번호 브랜치) main 카드 첫 줄의 브랜치 이름도 갱신한다. main에는 문서만, 런타임 병합은 소유자 승인 후에만.
- 사용량·시간이 떨어져 중간에 끊길 것 같으면 코드보다 이 기록을 먼저 남긴다. 다음 AI는 이 카드만 보고 이어간다.

## MetaMorph Breach (breach/ only)
For short resume requests such as "ㄱ" or "ㄱㄱ", begin with `breach/AI_RESUME.md` (current task and evidence pointers). Follow the scoped quality rules in `breach/AGENTS.md`. This entry point changes retrieval/reporting only; it does not reduce required tests or apply to Origin.

- Resolve the actual main and selected candidate HEAD once. Select a primary task and at most one independently actionable secondary task by default; keep all other tracks queued, not falsely reported as worked on. Honor explicit broader requests.
- Treat the resume card as the operational index. Do not also load DEV_START, ROADMAP, historical handoff, CI logs or full HTML by default. Read the relevant sections only when needed; this supersedes blanket document-loading wording in old handoffs. Use DEV_START for command details and AGENTS for required approval criteria.
- Use symbol navigation/source packets or exact file ranges. Return only necessary complete function bodies, owners/callers and overlapping context merged. Do not emit full monolithic HTML, complete commit diffs or repeated tool schemas into chat. If editing requires a whole file, handle it in the tool/runtime rather than echoing it; never replace from a truncated source.
- Query CI once per distinct SHA/run per session, returning status/conclusion/ID and relevant failure only. Pending is pending; switch to independent work rather than poll repeatedly. Do not claim actual background progress.
- Soft budget: routine non-source metadata <= 3000 characters returned to model per work unit, excluding required visual evidence and necessary failure details. Expand only when correctness or quality requires it; no truncation of code being edited or test evidence needed for approval. Record actual returned character count when measurable, not estimated quota savings.
- On close, update the resume card only with current actionable next steps, verified code SHA/run IDs, unresolved limits and links to durable detailed history. Preserve prior evidence. Keep the user-facing report concise: changes, verification, blockers, next tasks. Show the full progress table on request or a milestone, otherwise show only changed rows.
- Preserve the 12-point hero checklist, actual frame review, regression and release gates. Distinguish candidate code, document updates, CI success, visual approval and public deployment. No public merge solely to shorten workflow.
- **Lossless context policy:** budgets are soft retrieval targets, never quality gates. If a source packet is incomplete, dependency/ownership is uncertain, tests fail, or a change spans combat, FX, motion, persistence, input or shared systems, expand to complete definitions, callers, state transitions and affected heroes even beyond budget. Record the reason; never skip evidence to meet a character count. Preserve detailed history, hero-specific behavior, assets, tests and rollback paths. Do not deduplicate distinct creative behavior or split cohesive code solely for size. Compare representative task retrieval volume, correctness and regression scope before further optimization; stop or revert if quality or reproducibility declines. Do not claim account quota savings from character counts.
- A chat session's history/context limit and Codex account quota are not controlled by repository rules; report measured evidence, not guaranteed quota reduction.

For other directories, follow their own existing instructions; do not apply Breach-specific routing to Origin.
