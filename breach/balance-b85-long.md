# B85 — LV10 long-range duel audit

- 64 heroes, 2,016 unique non-mirror pairs, 4,032 side-swapped AI duels, 126 appearances per hero.
- Survival LV10, recommended profile (four item slots, engravings/mutations, transcendence), full HP and ultimate, 1,000 initial world-coordinate separation, 25 seconds maximum, 20 Hz simulated tick, flat platform, no walls, no shrinking ring, no XP growth. Seed identical on mirrored sides. Eight deterministic shards.
- 3622 duels ended with at least one KO, 410 reached the time limit without KO; 67 pairs classified as tied by averaged remaining HP ratio (difference below 3 percentage points). 39 actor appearances registered zero contributed damage (out of 8,064). 16144 state/coverage assertions passed. All heroes appeared 126 times.
- Pair score is based on mirrored average remaining HP share, not observed human win rate or individual KO rate. A draw counts 0.5. No balance changes were applied on this evidence alone.

|Hero|Pair score|KOs credited|Losses|Zero-damage appearances|
|---|---:|---:|---:|---:|
|FORGE|63/63|126|0|0|
|NEXUS|58.5/63|114|11|0|
|INTERCEPT|56.5/63|110|15|0|
|VANTAGE|54/63|98|24|0|
|SWITCHBACK|54/63|104|22|0|
|AURORA|54/63|102|20|0|
|MIRAGE|53.5/63|110|15|0|
|VOLT|52.5/63|97|27|0|
|ORBIT|51/63|104|22|0|
|CALIBER|50.5/63|99|27|0|
|CHRONOS|50/63|96|28|0|
|VECTOR|50/63|101|24|0|
|SERAPH|49.5/63|95|29|0|
|IGNIS|48.5/63|97|28|0|
|CANTOR|48/63|83|27|0|
|ONYX|45/63|71|29|1|
|MERIDIAN|44/63|71|49|0|
|PARALLAX|43.5/63|90|34|0|
|KESTREL|43.5/63|86|39|0|
|RELAYA|40/63|67|36|0|
|BARRAGE|39/63|63|50|0|
|MANTIS|39/63|75|46|2|
|WEAVER|38/63|78|47|0|
|RICOCHET|37.5/63|66|52|1|
|SPLINTER|37.5/63|77|46|0|
|ARCLIGHT|37/63|71|54|0|
|POLARIS|36.5/63|74|50|0|
|FULCRUM|35.5/63|77|47|1|
|SUTURE|35/63|47|46|0|
|REAPER|35/63|62|49|0|
|GLACIER|35/63|69|50|0|
|SHADE|29/63|55|64|1|
|TALON|29/63|48|61|0|
|TRIGON|28.5/63|57|65|0|
|VESPER|28/63|49|68|0|
|RUPTURE|27.5/63|46|67|1|
|AEGIS|27.5/63|37|52|0|
|TEMPEST|26/63|48|71|2|
|LATTICE|26/63|44|68|0|
|VITALIS|25/63|44|70|0|
|COLOSSUS|24.5/63|26|59|0|
|GRAVEN|23.5/63|39|61|0|
|RAMPART|22.5/63|17|55|0|
|RIVET|21.5/63|39|78|1|
|BLOOM|20.5/63|24|74|1|
|BANNERET|20/63|23|43|0|
|ARCANUM|20/63|41|82|0|
|RUBER|19.5/63|32|85|3|
|UPDRAFT|19/63|31|83|0|
|ESCROW|18.5/63|16|72|0|
|INERTIA|16.5/63|33|83|0|
|MORROW|16.5/63|26|84|0|
|LIMEN|15.5/63|23|94|0|
|BREAKNOT|14.5/63|17|73|0|
|SHIGURE|14/63|24|90|3|
|ASTRAEA|13/63|22|97|0|
|MONOLITH|11/63|27|97|0|
|PENDULUM|10.5/63|15|103|5|
|TESSEN|9/63|8|100|8|
|TECTON|7/63|7|101|2|
|BALLAST|7/63|6|80|0|
|ANCHOR|6.5/63|10|83|0|
|CAIRN|4/63|5|101|0|
|HALBERD|0.5/63|1|117|7|

## Follow-up
Run identical matrix at LV1 and LV5; compare to same-level short-range and terrain/cover tests. Investigate zero-damage cases for reach, targeting and bot ability selection before altering damage. Separate solo LV10 and team LV15; evaluate healing and ally shielding in team contexts. 20 Hz mocked AI is not a browser or human test; no live match or browser performance validation was performed.

Raw results: `tests/results/b85-lv10-long-*.json`.
