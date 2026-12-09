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
  const src = attrs.match(/\bsrc="(\.\/[^"]+)"/)?.[1];
  return src && !/\bdefer\b/.test(attrs) ? [fs.readFileSync(path.join(root, src), 'utf8')] : [];
 });
 const environment = mock.replace(',window={}', ',window=globalThis');
 return vm.runInNewContext(
  [environment, ...dependencies, source.slice(0, boot), 'mapInit();', `(() => { ${probe} })()`].join('\n'),
  {}, {filename: 'breach-engine-test.js'}
 );
}

module.exports = {runEngine};
