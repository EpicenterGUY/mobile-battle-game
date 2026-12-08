import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { runtimeFiles } from './vite.config.mjs';
const lab = dirname(fileURLToPath(import.meta.url));
const game = resolve(lab, '..');
const names = runtimeFiles();
let bytes = 0;
for (const name of names) {
  const original = readFileSync(resolve(game, name));
  const result = readFileSync(resolve(lab, 'dist', name));
  assert.deepEqual(result, original, name + ': classic runtime changed');
  bytes += result.length;
}
const probe = readFileSync(resolve(lab, 'dist/probe.html'), 'utf8');
assert.match(probe, /<script[^>]*type="module"[^>]*src=/);
console.log(JSON.stringify({unchangedRuntimeFiles:names.length, unchangedRuntimeBytes:bytes, probeBundled:true}));
