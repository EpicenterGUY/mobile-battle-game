# B307 independent audit handoff

Base: integration 36ee78e; public main 9c10ba0. Created during Codex interruption, without touching runtime, existing browser tests or integration branch. Codex's last uncommitted index.html / browser_b307_finish.py edits are not available on the remote base.

New: compare_b307_tracks.py. Use the six saved *-tracks.json files from each complete browser_b307_transitions.py current-mode run (no --baseline or --focus). The older script's --baseline mode intentionally does not emit all nine air paths; it is not a valid input for this comparator.

```sh
python breach/tests/compare_b307_tracks.py --self-test
python breach/tests/compare_b307_tracks.py /path/to/base /path/to/candidate --out comparison.json
```

Requires matching viewport/direction keys, path names, frame counts and phase sequences. For 54 Levant (vark) airborne SHIFT/X/E paths, reports minimum segment, maximum segment step, elbow movement beyond hand displacement, axis angle step, and same-tip movement, with peak frame index. Existing numerical segment thresholds retained; other metrics are diagnostic, not automatically approved. A matching phase sequence is necessary but not sufficient to prove identical input conditions; use the same capture script and settings for both runs. Does not assess pixels, gameplay, sound or physical devices. Exit 0 = numerical screen passed, 1 = threshold failure, 2 = malformed/incompatible input. New self-test CI: 48339401470; actual captured-track comparison remains unverified.

Next: inspect interrupted Codex workspace before merging. Reuse existing capture outputs if compatible; no duplicate browser runs solely for this tool. Compare each path, not only overall maximum. Keep visual approvals 2/12 and full approvals 0/20 unchanged until independently supported. Existing integration/release gates and main remain untouched. Cherry-pick only the comparator and optional CI workflow/docs after review; do not merge this entire branch into main.
