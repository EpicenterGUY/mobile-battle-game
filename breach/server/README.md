# BREACH online lobby — v0.35

This is the private-room lobby server, not the gameplay simulation.
No cloud instance is configured yet. Existing offline AI matches remain independent.

## Local development

Requires Node.js 22 or later.

From this directory:
```sh
npm install
npm test
npm start
```
Serve the repository root from a separate terminal (e.g. `python -m http.server 8000`).
Open `http://localhost:8000/breach/` in two browser tabs.
Choose Online, connect to `ws://localhost:8787/breach`, create a room, join from the other tab with its code, select ready in both tabs, then run the synchronization check as host.

## Hosting

Deploy a long-running Node process with WebSocket upgrade support; use the supplied PORT or set PORT. Put it behind a TLS reverse proxy with WebSocket support, exposing `wss://YOUR_HOST/breach`. Health check: GET /health.
Set ALLOWED_ORIGINS to the exact game-page origin(s), comma separated; GitHub Pages origin is allowed by default. Enter the deployed WSS endpoint in the game's Online tab. No secret keys are placed in the browser.

Room state is in process memory; one instance only for this prototype. A restart clears all rooms. Do not scale horizontally until shared room coordination exists. Origin checks are browser protections, not authentication. Add account authentication, abuse monitoring and deployment-specific IP limits before opening a public matchmaking service. Lobby state is not a match state. No authoritative combat, ranking, or reconnect token yet.

## Protocol 1

Server messages: hello, room (full authoritative roster), left, pong, error.
Client messages: create, join, hero, ready, launch_check, reset, leave, ping.
launch_check only verifies readiness and locks the room for a connection test; reset reopens it. Host changes and participant changes clear readiness.

Tests: npm test verifies transport-independent room rules; real WebSocket integration and device tests are still required. No dependency installation or production deployment was performed by this update.
