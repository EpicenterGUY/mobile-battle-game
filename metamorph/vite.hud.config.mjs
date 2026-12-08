import {defineConfig} from 'vite';
import {fileURLToPath} from 'node:url';
const at=p=>fileURLToPath(new URL(p,import.meta.url));
export default defineConfig({
 root:at('./'),publicDir:false,
 build:{outDir:at('./.vite-stage/hud/'),emptyOutDir:true,minify:false,
 lib:{entry:at('./ui/hud-math.ts'),name:'OriginHudMath',formats:['iife'],fileName:()=> 'origin-hud.js'}}
});
