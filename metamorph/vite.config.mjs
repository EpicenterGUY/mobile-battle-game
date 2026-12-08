import {defineConfig} from 'vite';
import {fileURLToPath} from 'node:url';
const at = p => fileURLToPath(new URL(p, import.meta.url));
// L6a: preserve classic-script loading semantics; migrate actual modules later.
export default defineConfig({
  root: at('./.vite-stage/'),
  publicDir: at('./.vite-stage/public/'),
  base: './',
  build: {
    outDir: at('./dist/'),
    emptyOutDir: true,
    copyPublicDir: true,
    lib: {
      entry: at('./.vite-stage/bridge.mjs'),
      formats: ['es'],
      fileName: () => 'vite-bridge.mjs'
    }
  }
});
