import { defineConfig } from 'vite';
import { copyFileSync, mkdirSync, readFileSync, rmSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const lab = dirname(fileURLToPath(import.meta.url));
const game = resolve(lab, '..');
const stage = resolve(lab, '.stage');
export function runtimeFiles() {
  const source = readFileSync(resolve(game, 'sw.js'), 'utf8');
  const list = source.match(/const resources\s*=\s*\[([^\]]*)\];/);
  if (!list) throw Error('Cannot locate precache resource list');
  const parts = list[1].split(',').map(part => part.trim());
  if (!parts.every(part => /^'[a-zA-Z0-9_./-]*'$/.test(part))) throw Error('Unsupported resource list format');
  const names = [...new Set([...parts.map(part => part.slice(1, -1)).filter(Boolean), 'sw.js'])];
  if (!names.includes('index.html') || names.some(name => name.startsWith('/') || name.split('/').includes('..'))) throw Error('Invalid runtime paths');
  return names;
}
function stageRuntime() {
  rmSync(stage, {recursive:true, force:true});
  mkdirSync(stage, {recursive:true});
  for (const name of runtimeFiles()) {
    const dest = resolve(stage, name);
    mkdirSync(dirname(dest), {recursive:true});
    const input = process.env.BREACH_TYPED_INPUT === '1' && name === 'input/rules.js'
      ? resolve(lab, '.typed/input-rules.js') : resolve(game, name);
    copyFileSync(input, dest);
  }
}
// The legacy service worker precaches both scope root and index.html.
 // Vite's dev HTML fallback does not necessarily serve a publicDir index at '/'.
function scopeRoot() {
  const install = server => {
    server.middlewares.use((req, res, next) => {
      if (req.url === '/') req.url = '/index.html';
      next();
    });
  };
  return {name:'breach-scope-root', configureServer:install, configurePreviewServer:install};
}
export default defineConfig(({command, isPreview}) => {
  if (!isPreview) stageRuntime();
  return {
    root: lab,
    plugins: [scopeRoot()],
    publicDir: stage,
    base: './',
    build: {
      outDir: resolve(lab, 'dist'),
      emptyOutDir: true,
      rolldownOptions: {input: resolve(lab, 'probe.html')}
    },
    server: {host:'127.0.0.1', port:5175, strictPort:true},
    preview: {host:'127.0.0.1', port:4175, strictPort:true}
  };
});
