import {defineConfig} from 'vite';
import {fileURLToPath} from 'node:url';
const at=p=>fileURLToPath(new URL(p,import.meta.url));
export default defineConfig({
 root:at('./'),publicDir:false,
 build:{outDir:at('./.vite-stage/input/'),emptyOutDir:true,minify:false,
 lib:{entry:at('./ui/input-geometry.ts'),name:'OriginInputGeometry',formats:['iife'],fileName:()=> 'origin-input.js'}}
});
