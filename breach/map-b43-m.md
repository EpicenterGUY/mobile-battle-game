# B43.M · Expanded arenas

- World width 3600→5400 (+50%). Top deck 255→90, five tiers vs four; ground 750, highest-to-ground span 495→660 (+33.3%). Characters, jump strength, base speed, weapon range and camera zoom unchanged. Sky boundary −220 supports upper-tier jumps/projectiles. All layouts rebuilt at full-size coordinates, not stretched.
- 11 supply points, relocated objectives/devices/spawn points; 16 unique survival starts, 30 distinct training dummy positions; team/mass forward deployment, frontline near-base deployment, transit +32% for 4s (was +22% for 3s). Final survival zone width preserved at 195. Mini overview shows terrain, allied/visible units, public objectives, view window; landscape >=650 CSS pixels only.
- 35485 checks; 32400 simulation ticks (3 arenas × mass/frontline/survival × 30s), 25123 mock Canvas calls. Graph connectivity checked, not proof that every jump is physically executable. Actual device visuals, control overlap/FPS and full-match pacing remain untested. Online lobby/server unchanged.

| Arena | Decks | Cover | Supplies | Devices | Zones |
|---|---:|---:|---:|---:|---|
| yard | 21 | 16 | 11 | 6 | A:2700:255, B:1830:420, C:3570:420 |
| foundry | 20 | 16 | 11 | 5 | A:2700:420, B:1792:585, C:3608:585 |
| spire | 23 | 16 | 11 | 6 | A:2700:255, B:1820:585, C:3580:585 |

| Arena | Mode | Deaths | Damage | Owned zones at 30s |
|---|---|---:|---:|---:|
| yard | mass | 2 | 1524 | 0 |
| yard | frontline | 1 | 394 | 3 |
| yard | survival | 7 | 3498 | 0 |
| foundry | mass | 3 | 1271 | 0 |
| foundry | frontline | 0 | 0 | 0 |
| foundry | survival | 7 | 3756 | 0 |
| spire | mass | 3 | 1663 | 0 |
| spire | frontline | 0 | 0 | 0 |
| spire | survival | 9 | 3632 | 0 |

Next B43.2: roster expansion and position-specific X review, plus real playtest of larger maps and subsequent pacing adjustments.

## Navigation follow-up

Initial frontline smoke tests found stationary jump/drop loops in foundry and spire. Replaced platform midpoint path cost with actual arrival position and goal-aligned transfer points, including destination walk cost. Follow-up 3 frontline simulations, 45 seconds each (16,200 ticks), seed 4311: first damage yard 7.5 s, foundry 5.8 s, spire 6.2 s; damage at 30 s respectively 1897, 2093, 1991. All three showed capture progress by 30 s. No finite-state errors. Small AI sample only; longer human play remains untested.
