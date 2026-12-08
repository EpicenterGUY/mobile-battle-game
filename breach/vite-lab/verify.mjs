import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { runtimeFiles } from './vite.config.mjs';
const lab = dirname(fileURLToPath(import.meta.url));
const game = resolve(lab, '..');
const names = runtimeFiles();
let bytes = 0;
let unchanged = 0;
const typed = process.env.BREACH_TYPED_INPUT !== '0';
for (const name of names) {
  const original = readFileSync(resolve(game, name));
  const result = readFileSync(resolve(lab, 'dist', name));
  if (typed && name === 'input/rules.js') {
    assert.deepEqual(result, readFileSync(resolve(lab, '.typed/input-rules.js')), 'typed runtime not staged');
    assert.deepEqual(result, original, 'generated input JS drift: npm run sync-input');
    unchanged++;
    bytes += result.length;
  } else {
    assert.deepEqual(result, original, name + ': classic runtime changed');
    unchanged++;
    bytes += result.length;
  }
}
const probe = readFileSync(resolve(lab, 'dist/probe.html'), 'utf8');
assert.match(probe, /<script[^>]*type="module"[^>]*src=/);
console.log(JSON.stringify({unchangedRuntimeFiles:unchanged, unchangedRuntimeBytes:bytes, probeBundled:true, typedInput:typed}));
