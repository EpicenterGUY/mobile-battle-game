'use strict';

// Newer painters take priority when more than one version handles a cue.
function drawExternalFollowArt(ctx, cue, ownTeam, low,
 drawB294Effect, drawB293Effect, drawB292Effect, drawB291Effect,
 drawB290Effect, drawB289Effect, drawB288Effect, drawB287Effect,
 drawB286Effect, drawB285Effect, drawB284Effect) {
 return drawB294Effect(ctx,cue,ownTeam,low)
  || drawB293Effect(ctx,cue,ownTeam,low)
  || drawB292Effect(ctx,cue,ownTeam,low)
  || drawB291Effect(ctx,cue,ownTeam,low)
  || drawB290Effect(ctx,cue,ownTeam,low)
  || drawB289Effect(ctx,cue,ownTeam,low)
  || drawB288Effect(ctx,cue,ownTeam,low)
  || drawB287Effect(ctx,cue,ownTeam,low)
  || drawB286Effect(ctx,cue,ownTeam,low)
  || drawB285Effect(ctx,cue,ownTeam,low)
  || drawB284Effect(ctx,cue,ownTeam,low);
}
