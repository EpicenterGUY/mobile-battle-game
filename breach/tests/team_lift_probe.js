// Controlled test-only route. No runtime mutation outside a disposable page.
({recipient, assisted})=>{
  deckMode='ascension';start();paused=true;
  elapsed=30;uid=0;actors=[];shots=[];fx=[];feed=[];mapInit();resetTactics();
  const x=6000,ground=750,upper=500;
  platforms=[{x:0,y:ground,w:W},{x:x-160,y:upper,w:320}];walls=[];
  const source=make(29,0,x-80),a=make(recipient,0,x),enemy=make(recipient,1,x);
  me=make(0,0,210,true,true);actors=[source,a,enemy];clearInput();
  for(const t of actors){
    placeBR(t,{x:t===source?x-80:x,y:ground},0);
    t.level=6;recalcBuild(t);t.hp=maxHP(t);t.angle=0;t.face=1;
  }
  source.mutations=[2,0];
  let accepted=null;
  if(assisted){
    accepted=skill(source,0);
    if(!accepted)throw Error('relay skill rejected');
  }
  const boost=b163JumpBoost(a,false), enemyBoost=b163JumpBoost(enemy,false);
  const plan=b164LiftPlan(a,x,upper);
  const valid=!!plan&&b168LiftValid(a,plan);
  const trajectory=[];let minY=a.y,landed=false,launch=null,consumed=null;
  for(let i=0;i<240;i++){
    elapsed+=STEP;
    physics(a,STEP,0,i===0,false);
    if(i===0){launch=a.vy;consumed=a.b163Lift?.owner===source;}
    minY=Math.min(minY,a.y);
    if(i%12===0)trajectory.push([i,a.x,a.y,a.vy,a.ground]);
    if(i>0&&a.ground){landed=true;break;}
  }
  const result={hero:HERO[a.hero].id,assisted,accepted,boost,enemyBoost,valid,
    launch,consumed,apex:ground-minY,landing:a.y,landed,
    after:b163JumpBoost(a,false),ward:a.wardBy===source.id,trajectory};
  if(!landed||enemyBoost!==1||result.after!==1)throw Error(JSON.stringify(result));
  if(assisted&&(!consumed||!valid||boost<=1||Math.abs(a.y-upper)>.01||!result.ward))throw Error(JSON.stringify(result));
  if(!assisted&&(boost!==1||consumed||valid||Math.abs(a.y-ground)>.01))throw Error(JSON.stringify(result));
  return result;
}
