# B248 — Vesper and free-arm stance QA

- Vesper: calm one-handed stance, distinct relay/link/ultimate gestures, charge and projectile art, relay device and expiry, line-of-sight HUD, translucent connection corridor, ward/speed effects, grouped ultimate warning and stage effects, phase dash style.
- Shared free-hand idle profile: 28 authored hero offsets and equipment-specific defaults. Existing two-handed grip conditions retained. Prevent shared idle override on Orbit, Aurora, Cantor, Mantis and Vesper.
- Numerical combat effects unchanged. Isolated checks: 800 Vesper hand coordinates, 4 interrupted cases, 70 equipment profile lookups, 16 linked/blocked branch assertions, 6 integration string checks, 1 inline JS syntax check = 897. Final corridor opacity-only adjustment and service worker parsed separately.
- Not verified: actual per-hero poses, continuous visual rendering, grip and layers, audio, trails, performance, real combat balance and deployment.
