# Repository AI entry point

## MetaMorph Breach (breach/ only)
For short resume requests such as "ㄱ" or "ㄱㄱ", begin with `breach/AI_RESUME.md` (current task and evidence pointers). Follow the scoped quality rules in `breach/AGENTS.md`. This entry point changes retrieval/reporting only; it does not reduce required tests or apply to Origin.

- Resolve the actual main and selected candidate HEAD once. Select a primary task and at most one independently actionable secondary task by default; keep all other tracks queued, not falsely reported as worked on. Honor explicit broader requests.
- Treat the resume card as the operational index. Do not also load DEV_START, ROADMAP, historical handoff, CI logs or full HTML by default. Read the relevant sections only when needed; this supersedes blanket document-loading wording in old handoffs. Use DEV_START for command details and AGENTS for required approval criteria.
- Use symbol navigation/source packets or exact file ranges. Return only necessary complete function bodies, owners/callers and overlapping context merged. Do not emit full monolithic HTML, complete commit diffs or repeated tool schemas into chat. If editing requires a whole file, handle it in the tool/runtime rather than echoing it; never replace from a truncated source.
- Query CI once per distinct SHA/run per session, returning status/conclusion/ID and relevant failure only. Pending is pending; switch to independent work rather than poll repeatedly. Do not claim actual background progress.
- Soft budget: routine non-source metadata <= 3000 characters returned to model per work unit, excluding required visual evidence and necessary failure details. Expand only when correctness or quality requires it; no truncation of code being edited or test evidence needed for approval. Record actual returned character count when measurable, not estimated quota savings.
- On close, update the resume card only with current actionable next steps, verified code SHA/run IDs, unresolved limits and links to durable detailed history. Preserve prior evidence. Keep the user-facing report concise: changes, verification, blockers, next tasks. Show the full progress table on request or a milestone, otherwise show only changed rows.
- Preserve the 12-point hero checklist, actual frame review, regression and release gates. Distinguish candidate code, document updates, CI success, visual approval and public deployment. No public merge solely to shorten workflow.
- A chat session's history/context limit and Codex account quota are not controlled by repository rules; report measured evidence, not guaranteed quota reduction.

For other directories, follow their own existing instructions; do not apply Breach-specific routing to Origin.
