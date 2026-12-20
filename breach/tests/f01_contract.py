"""F-01-V. Trust independent reference data, never the pair being tested."""
from collections import Counter
from copy import deepcopy
import gzip
import hashlib
import json
import math
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]/'evidence'
PIN = EVIDENCE/'f01'/'regressions.json'
BOOK = EVIDENCE/'f01v'/'expected.json.gz'
REJECT = 'monolith/E/-1/162/run'


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def unique(items):
    row = {}
    for k, value in items:
        require(k not in row, 'duplicate: '+k)
        row[k] = value
    return row


def read(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path,'rt',encoding='utf8') as f:
        return json.load(f,object_pairs_hook=unique)


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),
                                     allow_nan=False).encode()).hexdigest()


def prefix(row):
    return {k:v for k,v in row.items() if k!='detail'}


def check_row(key, row):
    hero, cast, side, distance, mode = key.split('/')
    length = 360 if cast.startswith('Q') else 120 if cast == 'B' else 240
    def valid(test, reason):
        require(test, key+' '+reason)
    valid(row['ticks']==length and len(bytes.fromhex(row['hash']))==32,'prefix')
    def inside(t, stop):
        return type(t) is int and 0<=t<stop
    for shot in row['launch']:
        valid(len(shot)==8 and inside(shot[0],length) and all(math.isfinite(v) for v in shot[1:7]),'launch')
    for tick, damage in row['events']:
        valid(inside(tick,length) and math.isfinite(damage) and damage!=0,'hp')
    valid(row['hitTick']==next((t for t,d in row['events'] if d>0),None),'hit tick')
    first = row['firstEffect']
    valid(first is None or inside(first,length),'onset')
    valid(row['ok'] is (key!=REJECT),'acceptance')
    detail = row['detail']
    stop = detail['stop']
    valid(isinstance(stop,int) and length<=stop<=length+1440,'duration')
    valid(detail['completed'] is True and detail['pending']==[],'unresolved')
    if key==REJECT:
        valid(detail['denial']=='정지 설치' and not detail['trace'] and first is None,'denial')
    active, issued = set(), set()
    launches, hp = [], []
    prior = -1
    observed = False
    for t,kind,source,target,*args in detail['trace']:
        valid(inside(t,stop) and t>=prior and source and target,'event order/attribution')
        prior = t
        if kind in ('shot','field','launch'):
            token = args[0]
            valid(token not in issued and source!='unknown','object source/id')
            active.add(token)
            issued.add(token)
            if kind=='launch':
                valid(source==hero and target=='trajectory','projectile owner')
                if t<length:
                    launches.append([t,*args[1:]])
        elif kind=='end':
            valid(args[0] in active,'unmatched end')
            active.remove(args[0])
        elif kind=='hp' and target=='enemy' and t<length:
            hp.append([t,-args[0]])
        else:
            valid(kind in ('damage','status','hp','cover'),'event kind')
        if t==first and kind!='end':
            observed=True
    valid(not active and (prior<0 or stop-1-prior>=24),'unfinished tail')
    valid(launches==row['launch'] and hp==row['events'],'inconsistent event streams')
    valid(first is None or observed,'missing effect')


def manifest():
    from browser_f01 import scenarios
    roster=read(EVIDENCE.parent/'standards/roster-order.json')['order']
    keys=[f'{hero}/{k}/{side}/{d}/{mode}' for _,hero in roster for k,side,d,mode in scenarios(hero)]
    require(len(roster)==70 and len(keys)==len(set(keys))==1408,'scenario manifest')
    return set(keys)


def validate(rows, keys):
    require(keys and set(rows)==keys,'missing/extra conditions')
    for key, pair in rows.items():
        require(isinstance(pair,list) and len(pair)==2,'option pair')
        for row in pair:
            check_row(key,row)


def anchored(rows):
    validate(rows,manifest())
    historical={k:list(map(prefix,v)) for k,v in rows.items()}
    require(digest(historical)==read(PIN)['fixed']['beforeSha256'],'unverified reference')
    return rows


def freeze(path):
    # Explicit, one-time generation from a fresh run of the old game only.
    rows=anchored(read(path))
    BOOK.parent.mkdir(exist_ok=True)
    raw=json.dumps(rows,separators=(',',':'),sort_keys=True).encode()
    with BOOK.open('xb') as f:
        f.write(gzip.compress(raw,mtime=0))
    print('contract',digest(rows))


def compare(before, after, oracle):
    from browser_f01 import classify
    keys=set(oracle)
    validate(before,keys)
    validate(after,keys)
    counts=Counter()
    for key in sorted(keys):
        base=oracle[key]
        require(before[key]==base,'historical drift: '+key)
        for i,row in enumerate(after[key]):
            # Exact ordered, attributed event inventory and end state as well as fixed-window hash.
            require(row==base[0], f'OFF reference mismatch: {key} option {i}')
        r=after[key][0]
        counts[classify(r)]+=1
        counts['baseline-diff']+=base[0]!=base[1]
        counts['tail-events']+=any(e[0]>=r['ticks'] for e in r['detail']['trace'])
    return dict(counts)


def verified(before,after):
    oracle=anchored(read(BOOK))
    require(digest(oracle)==(BOOK.parent/'expected.sha256').read_text().strip(),'extension drift')
    return compare(before,after,oracle)


def self_test():
    book=anchored(read(BOOK))
    key='glacier/B/1/215/idle'
    # Keep another positive case so the old global "any effect" guard cannot help.
    keys=[key,'astraea/B/1/215/idle',REJECT]
    oracle={k:book[k] for k in keys}
    before=deepcopy(oracle)
    after={k:[deepcopy(v[0]),deepcopy(v[0])] for k,v in before.items()}
    require(compare(before,after,oracle)['not-fired']==1,'expected stationary-only denial')
    print('retain monolith moving E denial')
    missed=read(BOOK.parent/'miss.json')
    miss='glacier/B/1/1300/idle'
    compare({miss:missed[0]},{miss:missed[1]},{miss:missed[0]})
    for pair in missed:
        for r in pair:
            require(r['launch'] and not r['events'] and
                    [e[1] for e in r['detail']['trace']]==['launch','end'],'invalid miss fixture')
    print('retain actual out-of-range projectile miss')

    def reject(label,fn):
        try:
            fn()
        except ValueError as err:
            print('reject',label,'-',err)
        else:
            raise AssertionError('accepted '+label)

    def mutate(label,edit):
        left,right=deepcopy(before),deepcopy(after)
        for row in left[key]+right[key]:
            edit(row)
        reject(label,lambda:compare(left,right,oracle))

    def remove_effect(row):
        row.update(firstEffect=None,hitTick=None,events=[],launch=[])
        row['detail']['trace']=[]
    def remove_shot(row):
        row['launch']=[]
        row['firstEffect']=row['hitTick']
        row['detail']['trace']=[e for e in row['detail']['trace'] if e[1] not in ('launch','end')]
    def move(row):
        row['launch'][0][1]+=1
        row['detail']['trace'][0][5]+=1
    def retime(row):
        row['hitTick']+=1
        row['events'][0][0]+=1
        for event in row['detail']['trace'][1:]:
            event[0]+=1
    def late(row):
        # Internally consistent delayed trace even after the original cutoff.
        row.update(launch=[],hitTick=None,events=[],firstEffect=None)
        for e in row['detail']['trace']:
            e[0]+=row['ticks']+1
        row['detail']['stop']+=row['ticks']+1
    mutate('symmetric missing effect',remove_effect)
    mutate('symmetric missing launch',remove_shot)
    mutate('coordinated position drift',move)
    mutate('coordinated hit tick drift',retime)
    mutate('delayed past original horizon',late)
    mutate('truncated trace',lambda r:r['detail'].update(trace=[]))
    mutate('unresolved projectile',lambda r:r['detail'].update(completed=False,pending=['live']))
    left=deepcopy(before)
    left[key][1]['launch'][0][0]=120
    reject('old ON out of window',lambda:compare(left,after,oracle))
    reject('empty observation',lambda:compare({}, {}, oracle))
    reject('missing case',lambda:compare(before,{k:v for k,v in after.items() if k!=key},oracle))
    reject('duplicate key',lambda:json.loads('{"case":[], "case":[]}',object_pairs_hook=unique))
    right=deepcopy(after)
    right[key][1]['detail']['trace'][1][3]='ally'
    reject('wrong target',lambda:compare(before,right,oracle))
    print('self-test OK')
