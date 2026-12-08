// Controlled test-only route. No runtime mutation outside a disposable page.
({recipient, assisted, expectedPlan=true})=>{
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
  // Preserve rejection of genuinely blocked routes; obstacles are inserted
  // after the support cast so the test isolates navigation, not link targeting.
  walls=[{x:x-20,y:585,w:40,h:40,hp:100}];
  const wallBlocked=!b164LiftPlan(a,x,upper);
  walls=[];
  platforms.push({x:x-100,y:620,w:200});
  const otherPlatformBlocked=!b164LiftPlan(a,x,upper);
  platforms.pop();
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
    launch,consumed,apex:ground-minY,landing:a.y,landed,wallBlocked,otherPlatformBlocked,
    after:b163JumpBoost(a,false),ward:a.wardBy===source.id,trajectory};
  // Re-enter the original valid link location without starting a new life.
  a.x=a.px=x;a.y=a.py=ground;a.ground=true;
  result.reenterBoost=b163JumpBoost(a,false);
  if(!landed||enemyBoost!==1||result.after!==1||result.reenterBoost!==1||!wallBlocked||!otherPlatformBlocked)throw Error(JSON.stringify(result));
  if(assisted&&(!consumed||valid!==expectedPlan||boost<=1||Math.abs(result.landing-upper)>.01||!result.ward))throw Error(JSON.stringify(result));
  if(!assisted&&(boost!==1||consumed||valid||Math.abs(result.landing-ground)>.01))throw Error(JSON.stringify(result));
  return result;
}
