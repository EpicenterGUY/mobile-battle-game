const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

// Execute the same classic scripts as the game, stopping before UI boot.
function runEngine(mock, probe) {
 const root = path.join(__dirname, '..');
 const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
 const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/g)];
 const engine = scripts.findIndex(([, attrs, body]) => !attrs && body.includes('const BREACH_BUILD='));
 if (engine < 0) throw Error('Breach engine script is missing');
 const source = scripts[engine][2];
 const boot = source.lastIndexOf("\nif(window!==parent&&new URLSearchParams(location.search)");
 if (boot < 0) throw Error('Breach UI bootstrap is missing');
 const dependencies = scripts.slice(0, engine).flatMap(([, attrs]) => {
  // Only local classic scripts belong in the VM. The query and fragment
  // are URL metadata, never part of the filesystem path.
  const sources = [...attrs.matchAll(/\s+src\s*=\s*(["'])(.*?)\1(?=\s|$)/gi)];
  if (!sources.length && !/\s+src\b/i.test(attrs)) return [];
  if (sources.length !== 1 || /\s+src\b/i.test(attrs.replace(sources[0][0], ''))) {
   throw Error('Invalid script src attribute');
  }
  const [file] = sources[0][2].split(/[?#]/, 1);
  if (!/^\.\/(?:[\w-]+\/)*[\w.-]+\.js$/.test(file)) {
   throw Error('Invalid local script path: ' + file);
  }
  const local = path.resolve(root, file);
  if (fs.realpathSync(local) !== local || !fs.statSync(local).isFile()) {
   throw Error('Expected a regular local script: ' + file);
  }
  // Deferred UI code must exist but does not execute before engine boot.
  const remaining = attrs.replace(sources[0][0], '');
  return /\sdefer(?:\s|=|$)/i.test(remaining) ? [] : [fs.readFileSync(local, 'utf8')];
 });
 const environment = mock.replace(',window={}', ',window=globalThis');
 return vm.runInNewContext(
  [environment, ...dependencies, source.slice(0, boot), 'mapInit();', `(() => { ${probe} })()`].join('\n'),
  {}, {filename: 'breach-engine-test.js'}
 );
}

module.exports = {runEngine};
