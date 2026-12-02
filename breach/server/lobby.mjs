// BREACH v0.35: transport-independent, server-owned room state.
export function createLobby({randomCode,now=Date.now,maxRooms=256}){
  const rooms=new Map(),clients=new Map();
  const modes=new Set(['team','mass','frontline','survival']),arenas=new Set(['yard','foundry','spire']);
  const fail=(c,code)=>c.send({type:'error',code});
  const view=r=>({type:'room',code:r.code,host:r.host,mode:r.mode,arena:r.arena,revision:r.revision,capacity:r.capacity,phase:r.phase,players:[...r.players.values()].map(({id,name,hero,ready})=>({id,name,hero,ready}))});
  const publish=r=>{r.revision++;for(const p of r.players.values())clients.get(p.id)?.send(view(r));};
  const leave=c=>{const r=rooms.get(c.room);c.room=null;if(!r)return;r.players.delete(c.id);if(!r.players.size){rooms.delete(r.code);return;}if(r.host===c.id)r.host=r.players.keys().next().value;r.phase='lobby';for(const p of r.players.values())p.ready=false;publish(r);};
  const validHero=h=>Number.isInteger(h)&&h>=0&&h<15;
  const cleanName=n=>typeof n==='string'?n.replace(/[\u0000-\u001f\u007f]/g,'').trim().slice(0,20):'';
  const attach=(id,send)=>{const c={id,send,room:null};clients.set(id,c);send({type:'hello',protocol:1,id});return c;};
  const detach=c=>{leave(c);clients.delete(c.id);};
  function handle(c,m){
    if(!m||typeof m!=='object'||Array.isArray(m))return fail(c,'BAD_MESSAGE');
    if(m.type==='ping'){if(Number.isFinite(m.sent))c.send({type:'pong',sent:m.sent,serverTime:now()});return;}
    if(m.type==='leave'){leave(c);c.send({type:'left'});return;}
    if(m.type==='create'||m.type==='join'){
      if(c.room)return fail(c,'ALREADY_IN_ROOM');
      const name=cleanName(m.name);if(!name||!validHero(m.hero))return fail(c,'BAD_PROFILE');
      let r;
      if(m.type==='create'){
        if(!modes.has(m.mode)||!arenas.has(m.arena))return fail(c,'BAD_SETTINGS');
        if(rooms.size>=maxRooms)return fail(c,'SERVER_FULL');
        let code;for(let i=0;i<32;i++){const k=randomCode();if(!rooms.has(k)){code=k;break;}}if(!code)return fail(c,'SERVER_FULL');
        r={code,host:c.id,mode:m.mode,arena:m.arena,capacity:m.mode==='survival'?16:m.mode==='team'?6:10,phase:'lobby',revision:0,players:new Map()};rooms.set(code,r);
      }else{
        if(typeof m.code!=='string'||!/^[A-Z2-9]{6}$/.test(m.code))return fail(c,'BAD_CODE');
        r=rooms.get(m.code);if(!r)return fail(c,'NOT_FOUND');
        if(r.phase!=='lobby')return fail(c,'ROOM_LOCKED');
        if(r.players.size>=r.capacity)return fail(c,'ROOM_FULL');
      }
      c.room=r.code;r.players.set(c.id,{id:c.id,name,hero:m.hero,ready:false});for(const p of r.players.values())p.ready=false;publish(r);return;
    }
    const r=rooms.get(c.room),p=r?.players.get(c.id);if(!p)return fail(c,'NOT_IN_ROOM');
    if(m.type==='reset'){if(c.id!==r.host)return fail(c,'HOST_ONLY');r.phase='lobby';for(const x of r.players.values())x.ready=false;publish(r);return;}
    if(r.phase!=='lobby')return fail(c,'ROOM_LOCKED');
    if(m.type==='hero'){if(!validHero(m.hero))return fail(c,'BAD_PROFILE');p.hero=m.hero;p.ready=false;publish(r);return;}
    if(m.type==='ready'){if(typeof m.ready!=='boolean')return fail(c,'BAD_MESSAGE');p.ready=m.ready;publish(r);return;}
    if(m.type==='launch_check'){if(c.id!==r.host)return fail(c,'HOST_ONLY');if(r.players.size<2||![...r.players.values()].every(x=>x.ready))return fail(c,'NOT_READY');r.phase='checked';publish(r);return;}
    fail(c,'UNKNOWN_COMMAND');
  }
  return {attach,detach,handle,rooms};
}
