# B124n — Signature synergy

Baseline B124m: 128 scripted practice sequences (64 heroes × left/right), each casting SHIFT/E/Q against a dummy and injured ally, all casts accepted. 126 sequences caused enemy damage; Escrow's two team-support sequences instead restored ally health. Not guaranteed combos or matchup balance; fixed distances and timing can produce misses.

Changes: Ruber X does not consume HP at maximum 3 blood stacks; SHIFT cost/damage remains intact. Tessen open E slows in every mode (1.2s survival, 0.8s elsewhere), line of sight required, non-survival knock parameter 100→60. Tessen visual floor constraint uses actual folded/open fan outline. Added distinct resource/position advice for Arcanum, Ruber, Astraea, Tessen, Escrow; updated affected skill descriptions.

Post-change: 60 assertions passed for Ruber, Tessen, Arcanum and Astraea in three modes and both directions, including real HP damage/healing, slow and resource/job checks. Actual delayed rune/star hit rates and all-pairs balance not verified by these assertions. No damage coefficient changes. No physical-device or pixel-level layer review. Cache v253.
