# B246 QA

- Shared dash rendering uses five silhouettes, actual velocity direction, short 0.14–0.20 s lifetimes, 30 Hz periodic trail sampling; existing visibility and budget retained.
- Cantor offhand separates movement, airborne, crouch, attack and cast gestures; reach limiter and main hand retained.
- Kestrel keeps two-handed carbine rig; enhanced air round, charge and ammunition feedback, boosted dive, escape and bomb warning/impact. No intended damage, cooldown or movement changes.
- 500 sampled Cantor arm coordinates + 4 interruption bypass checks; 300 dash samples (60 detected IDs × 5 directions), 2 style/stop checks, 1 complete inline JS syntax check = 807. Service worker syntax checked separately.
- Not verified: remaining roster samples, live browser visuals, weapon grip/layering, continuous animation, residual trails, audio, device performance, live balance, deployment.
