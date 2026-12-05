# B124m — Combo flow

Normal skill/ultimate follow-up inputs are accepted for up to 0.52s of recovery (was 0.34s); queued normal inputs may extend through the next legal recovery, capped at 0.86s from press. Long cooldown, unready ultimate, silence and recovery gates remain enforced. Mobility and extra skills retain their prior window. HUD labels queued locked skills; codex uses authored tactical sequences and warns about shared resources.

Mock simulation: 384 cases (64 heroes × two directions × three mutation settings), all opening casts succeeded. E accepted/used 374→384; Q accepted 374→384, used 40→384. These are rapid SHIFT/E/Q input delivery tests on practice fixtures, not confirmed hits, damage or optimal combos. Long cooldown, unavailable ultimate and silence rejection passed. 640 head rendering calls passed mock execution, not pixel-level QA. No damage coefficient edits. Offline cache v252.
