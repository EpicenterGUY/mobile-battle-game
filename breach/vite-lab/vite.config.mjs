import { defineConfig } from 'vite';
import { execFileSync } from 'node:child_process';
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
const typedEnabled = () => process.env.BREACH_TYPED_INPUT !== '0';
const typedSource = resolve(lab, 'typed/input-rules.ts');
const typedConfig = resolve(lab, 'tsconfig.input.json');
const typedOutput = resolve(lab, '.typed/input-rules.js');
function compileTyped() {
  execFileSync(process.execPath, [resolve(lab, 'node_modules/typescript/bin/tsc'), '-p', typedConfig], {cwd:lab, stdio:'pipe'});
}
function runtimeSource(name) {
  return typedEnabled() && name === 'input/rules.js' ? typedOutput : resolve(game, name);
}
function stageRuntime() {
  if (typedEnabled()) compileTyped();
  rmSync(stage, {recursive:true, force:true});
  mkdirSync(stage, {recursive:true});
  for (const name of runtimeFiles()) {
    const dest = resolve(stage, name);
    mkdirSync(dirname(dest), {recursive:true});
    copyFileSync(runtimeSource(name), dest);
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
// Refresh only requested runtime files before Vite serves them. Classic scripts
// require a browser reload; this deliberately does not claim state-preserving HMR.
function refreshLegacyOnRequest() {
  return {
    name:'breach-live-source',
    configureServer(server) {
      let typedSnapshot = typedEnabled() ? readFileSync(typedSource,'utf8') : '';
      let configSnapshot = typedEnabled() ? readFileSync(typedConfig,'utf8') : '';
      const allowed = new Set(runtimeFiles());
      server.middlewares.use((req,res,next) => {
        if (req.method !== 'GET' && req.method !== 'HEAD') return next();
        const name = (req.url || '').split('?')[0].slice(1);
        if (!allowed.has(name)) return next();
        try {
          if (typedEnabled() && name === 'input/rules.js') {
            const source = readFileSync(typedSource,'utf8');
            const config = readFileSync(typedConfig,'utf8');
            if (source !== typedSnapshot || config !== configSnapshot) {
              compileTyped();
              typedSnapshot=source; configSnapshot=config;
            }
          }
          const source = runtimeSource(name), dest=resolve(stage,name);
          if (!readFileSync(source).equals(readFileSync(dest))) copyFileSync(source,dest);
          next();
        } catch (error) {
          server.config.logger.error(String(error));
          res.statusCode=500;
          res.setHeader('Content-Type','text/plain; charset=utf-8');
          res.end('Breach runtime refresh failed; check dev server output.');
        }
      });
    }
  };
}
export default defineConfig(({command, isPreview}) => {
  if (!isPreview) stageRuntime();
  return {
    root: lab,
    define: {__BREACH_BUILD__: JSON.stringify(readFileSync(resolve(game,'index.html'),'utf8').match(/name="breach-build" content="(B[0-9.]+)"/)[1])},
    plugins: [scopeRoot(), refreshLegacyOnRequest()],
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
