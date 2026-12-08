// B297 isolated ASCENSION observation: actual native tick/AI/objective rules.
// No gameplay function is replaced with a mock; observers forward original calls.
({teams, seed, seconds, scenario='native'}) => {
  if (teams.length !== 2 || teams.some(t => t.length !== 3 || new Set(t).size !== 3 ||
      t.some(i => !Number.isInteger(i) || !HERO[i]))) throw Error('invalid roster');
  const rng = Math.random, oldDamage = damageCredit, oldSkill = skill, oldBot = bot, oldSpeed=giveAuxSpeed, oldJump=b163JumpBoost, oldPulse=auroraPulse, oldRelay=b167Relay, oldLiftPlan=b164LiftPlan;
  let casting=null, pulseOwner=null, rngCalls=0;
  if(!['native','contact'].includes(scenario))throw Error('unknown fixture');
  let state = seed >>> 0;
  Math.random = () => {
    rngCalls++;
    state = (Math.imul(1664525,state)+1013904223)>>>0;
    return state/4294967296;
  };
  try {
    deckMode='ascension';
    start(); // native map, mode and lifecycle setup; synchronous before next RAF
    paused=true;
    if (mode!=='ascension' || !running) throw Error('native start failed');
    elapsed=0; uid=0; score=[0,0]; actors=[]; shots=[]; fx=[]; feed=[];
    mapInit(); resetTactics();
    me=make(0,0,210,true,true); // detached UI observer, NOT one of the six combatants
    clearInput();
    const players=[];
    for(let t=0;t<2;t++) for(const hero of teams[t]){
      const a=make(hero,t,t?W-210:210);
      players.push(a); actors.push(a);
      placeBR(a,deploymentPoint(a,true),2.5);
    }
    b71aCreate();
    if(scenario==='contact'){
      // Diagnostic only: same level, full HP, default mutations/gear, central
      // ground deployment on the real map. No forced targeting or skill casts.
      for(const a of players){
        const slot=a.id%3;
        const p=validMapSite(W/2+(a.team?1:-1)*(220+slot*70),750);
        placeBR(a,p,2.5);
        a.level=6;recalcBuild(a);a.hp=maxHP(a);
      }
    }
    const observed=new Map(players.map(a=>[a,{pvpDamage:0,pveDamage:0,
      accepted:{},rejected:{},botTicks:0,aliveSamples:0,auxSpeedSamples:0,
      directAllySpeed:0,directSelfSpeed:0,unknownSpeed:0,enemyNearSamples:0,
      allyJumpsReceived:0,allyJumpsProvided:0,selfJumps:0,jumpSources:{},pulseAllySpeed:0,pulseSelfSpeed:0,
      relayCreated:0,relayTargeted:0,liftAvailableSamples:0,liftPlanCalls:0,liftPlans:0,allyNearSamples:0}]));
    damageCredit=function(a,b,n){
      const out=oldDamage.apply(this,arguments), m=observed.get(a);
      if(m && n>0 && a.team!==b.team){
        if(b.b71Neutral)m.pveDamage+=n;
        else if(observed.has(b))m.pvpDamage+=n;
      }
      return out;
    };
    skill=function(a,k){
      const previous=casting;casting=a;
      try{
        const out=oldSkill.apply(this,arguments),m=observed.get(a);
        if(m){const record=out?m.accepted:m.rejected;record[k]=(record[k]||0)+1;}
        return out;
      }finally{casting=previous;}
    };
    bot=function(a,dt){
      const m=observed.get(a); if(m)m.botTicks++;
      return oldBot.apply(this,arguments);
    };
    giveAuxSpeed=function(a,n,t){
      const before=[a.auxSpeedT,a.auxSpeedValue];
      const out=oldSpeed.apply(this,arguments);
      const m=observed.get(a);
      if(m&&(before[0]!==a.auxSpeedT||before[1]!==a.auxSpeedValue)){
        if(pulseOwner===a)m.pulseSelfSpeed++;
        else if(observed.has(pulseOwner)&&pulseOwner.team===a.team)m.pulseAllySpeed++;
        else if(casting===a)m.directSelfSpeed++;
        else if(observed.has(casting)&&casting.team===a.team)m.directAllySpeed++;
        else m.unknownSpeed++;
      }
      return out;
    };
    auroraPulse=function(a){
      const previous=pulseOwner;pulseOwner=a;
      try{return oldPulse.apply(this,arguments);}finally{pulseOwner=previous;}
    };
    b163JumpBoost=function(a,consume=false){
      const value=oldJump.apply(this,arguments);
      const m=observed.get(a),source=a.b163Lift?.owner;
      if(consume&&value>1&&m&&observed.has(source)){
        const key=HERO[source.hero].id+':'+a.b163Lift.slot;
        m.jumpSources[key]=(m.jumpSources[key]||0)+1;
        if(source===a)m.selfJumps++;
        else if(source.team===a.team){m.allyJumpsReceived++;observed.get(source).allyJumpsProvided++;}
      }
      return value;
    };
    b167Relay=function(a,p,ally,boost){
      const out=oldRelay.apply(this,arguments);
      if(observed.has(a))observed.get(a).relayCreated++;
      if(ally&&ally!==a&&observed.has(ally))observed.get(ally).relayTargeted++;
      return out;
    };
    b164LiftPlan=function(a,tx,ty){
      const result=oldLiftPlan.apply(this,arguments), m=observed.get(a);
      if(m){m.liftPlanCalls++;if(result)m.liftPlans++;}
      return result;
    };
    const checkpoints=[];
    const snapshot=()=>({
      elapsed:+elapsed.toFixed(4), score:[...score], progress:[...b71.progress],
      hold:[...b71.hold], winner:b71.winner,
      players:players.map(a=>({id:a.id,hero:HERO[a.hero].id,team:a.team,
        level:a.level,hp:a.hp,x:a.x,y:a.y,kills:a.kills,deaths:a.deaths,
        carry:a.b71Carry||0,items:[...a.items],mutations:[...a.mutations],
        contrib:{...a.contrib},...structuredClone(observed.get(a))}))
    });
    for(let i=0;i<Math.round(seconds/STEP)&&running&&!finished;i++){
      tick(STEP);
      if((i+1)%120===0){
        for(const a of players){
          const m=observed.get(a);
          if(b47Live(a)&&a.protect<=0){
            m.aliveSamples++;
            if(players.some(b=>b!==a&&b.team===a.team&&b47Live(b)&&Math.hypot(a.x-b.x,a.y-b.y)<=300))m.allyNearSamples++;
            if(b163Sources(a).some(f=>f.owner!==a))m.liftAvailableSamples++;
            if(a.auxSpeedT>0&&a.auxSpeedValue>0)m.auxSpeedSamples++;
            if(players.some(b=>b.team!==a.team&&b47Live(b)&&b.protect<=0&&Math.hypot(a.x-b.x,a.y-b.y)<=500))m.enemyNearSamples++;
          }
        }
      }
      if((i+1)%3600===0)checkpoints.push(snapshot());
    }
    const final=snapshot();
    if(players.some(a=>a.isPlayer||a.dummy||a===me)||players.length!==6||
       actors.some(a=>a===me)||final.players.some(a=>!a.botTicks))
      throw Error('not six native AI combatants');
    if(!finished && Math.abs(final.elapsed-seconds)>.01)throw Error('short run');
    return {build:BREACH_BUILD,seed,teams,seconds,scenario,rngCalls,step:STEP,checkpoints,final};
  } finally {
    Math.random=rng;damageCredit=oldDamage;skill=oldSkill;bot=oldBot;giveAuxSpeed=oldSpeed;b163JumpBoost=oldJump;auroraPulse=oldPulse;b167Relay=oldRelay;b164LiftPlan=oldLiftPlan;
    paused=true;
  }
}
