// node metamorph/tests/art-qa-roster.cjs
// UI wiring regression; fake DOM and renderer, not pixel/engine evidence.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../art-qa.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const nodes=new Map(),frames=[],calls=[];
function el(tag){return {tag,children:[],value:'',disabled:false,textContent:'',width:0,height:0,events:{},replaceChildren(...items){this.children=items},append(...items){this.children.push(...items)},add(item){this.children.push(item)},addEventListener(k,fn){this.events[k]=fn},getContext(){return {clearRect(){},getImageData(){return {data:new Uint8Array([0,0,0,255])}}}}}}
const document={getElementById(id){if(!nodes.has(id))nodes.set(id,el(id));return nodes.get(id)},createElement:el},$=document.getElementById;
for(const [id,v] of Object.entries({group:'all',phase:'idle',slot:'0',variant:'-1',angle:'0',age:'50',size:'30'}))$(id).value=v;
$('frame').contentWindow={metamorphArtQA:{version:'test',names:()=>Array.from({length:40},(_,i)=>'Hero '+i),variants:id=>id===4?6:7,sample(g,id,a,k,v){calls.push({id,k,v});return {weapon:'weapon',clip:'clip',tip:{x:0,y:0},rig:{main:{x:0,y:0},off:{x:0,y:0},weapon:{x:0,y:0}}}}}};
new Function('document','Option','requestAnimationFrame',script)(document,function(t,v){this.text=t;this.value=v},fn=>{frames.push(fn);return frames.length});
$('frame').events.load();
assert.equal($('grid').children.length,40);assert.equal($('group').children.length,11);assert.match($('status').textContent,/40\/40/);
$('group').value='4';$('group').events.change();assert.equal($('grid').children.length,4);
$('phase').value='release';$('variant').value='6';calls.length=0;$('variant').events.input();
assert.deepEqual(calls.map(c=>c.id),[5,6,7]);assert.match($('status').textContent,/3\/4/);
calls.length=0;$('audit').onclick();assert.equal($('group').disabled,true);
assert.ok(calls.length>0&&calls.every(c=>c.id>=4&&c.id<=7));
$('stop').onclick();frames.shift()(0);assert.equal($('group').disabled,false);
console.log('art QA roster: 9 mock UI checks passed');
