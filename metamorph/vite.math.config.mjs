import {defineConfig} from 'vite';
import {fileURLToPath} from 'node:url';
const at=p=>fileURLToPath(new URL(p,import.meta.url));
export default defineConfig({
 root:at('./'),
 publicDir:false,
 build:{
  outDir:at('./.vite-stage/math/'),
  emptyOutDir:true,
  minify:false,
  lib:{entry:at('./core/math.ts'),name:'OriginMath',formats:['iife'],fileName:()=> 'origin-math.js'}
 }
});
