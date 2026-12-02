import {createServer} from 'node:http';
import {randomInt,randomUUID} from 'node:crypto';
import {WebSocketServer,WebSocket} from 'ws';
import {createLobby} from './lobby.mjs';
const PORT=Number(process.env.PORT||8787);
const allowed=new Set((process.env.ALLOWED_ORIGINS||'https://epicenterguy.github.io,http://localhost:8000,http://127.0.0.1:8000').split(',').map(x=>x.trim()).filter(Boolean));
const alphabet='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const lobby=createLobby({randomCode:()=>Array.from({length:6},()=>alphabet[randomInt(alphabet.length)]).join('')});
const server=createServer((req,res)=>{if(req.url==='/health'){res.writeHead(200,{'Content-Type':'application/json','Cache-Control':'no-store'});res.end(JSON.stringify({ok:true,protocol:1}));}else{res.writeHead(404);res.end();}});
const wss=new WebSocketServer({noServer:true,maxPayload:2048,perMessageDeflate:false});
server.on('upgrade',(req,socket,head)=>{
  if(req.url!=='/breach'||!allowed.has(req.headers.origin)||wss.clients.size>=512){socket.write('HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n');socket.destroy();return;}
  wss.handleUpgrade(req,socket,head,ws=>wss.emit('connection',ws));
});
wss.on('connection',ws=>{
  ws.alive=true;let windowAt=Date.now(),count=0;
  const c=lobby.attach(randomUUID(),m=>{if(ws.readyState===WebSocket.OPEN){if(ws.bufferedAmount>65536){ws.terminate();return;}ws.send(JSON.stringify(m));}});
  ws.on('pong',()=>{ws.alive=true;});
  ws.on('message',(raw,binary)=>{
    if(binary){ws.close(1003,'text only');return;}
    const t=Date.now();if(t-windowAt>=1000){windowAt=t;count=0;}if(++count>12){ws.close(1008,'rate limit');return;}
    let m;try{m=JSON.parse(raw.toString());}catch{ws.close(1007,'invalid JSON');return;}
    lobby.handle(c,m);
  });
  ws.on('error',()=>ws.terminate());ws.on('close',()=>lobby.detach(c));
});
const timer=setInterval(()=>{for(const ws of wss.clients){if(!ws.alive){ws.terminate();continue;}ws.alive=false;ws.ping();}},15000);
timer.unref();server.listen(PORT,'0.0.0.0',()=>console.log('BREACH lobby listening on '+PORT));
