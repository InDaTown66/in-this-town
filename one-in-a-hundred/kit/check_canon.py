"""Run inside epNN after build and `run.cjs ev`: python3 ../kit/check_canon.py NN
Stops the episode if voices, power, kill count or gear do not follow on from the last one."""
import json,sys
n=int(sys.argv[1]);C=json.load(open('../canon.json'));bad=[];log={e['ep']:e for e in C['log']}
if n not in log:sys.exit(f'Add episode {n} to "log" in canon.json first (same fields as episode 1).')
e=log[n];p=log.get(n-1)
if n>1:
    if not p:bad.append(f'episode {n-1} is missing from the log')
    else:
        for a,b in(('power_start','power_end'),('counter_start','counter_end')):
            if e[a]!=p[b]:bad.append(f'{a} is {e[a]} but episode {n-1} ended on {p[b]}')
        lost=[g for g in p['gear_on'] if g not in e['gear_on'] and g not in e.get('lost',[])]
        if lost:bad.append(f'gear vanished without being lost: {lost}')
k=e['counter_start'];d=0
for x in e['kills']:
    k+=x
    if k>=100 and not e.get('drop_exception'):k-=100;d+=1 # with a drop_exception the counter goes on past 100 (episodes 36 to 38, planned)
if e.get('reset'):k=0 # a real drop after a run past 100 (episode 39): the counter goes to 0
if k!=e['counter_end']:bad.append(f"kills add up to counter {k}, not {e['counter_end']}")
if d!=len(e['drops']) and not e.get('drop_exception'):bad.append(f"{d} drops earned but {len(e['drops'])} listed (if the story breaks the rule on purpose, add drop_exception with the reason)")
for g in e['gear_on']+e['drops']:
    if g not in C['gear']:bad.append(f'{g} is not described in "gear"')
tot=3+sum(C['gear'][g]['power']+C['gear'][g].get('per_kill',0)*e['counter_end'] for g in e['gear_on'] if g in C['gear'])+sum(s['power'] for s in C['skills'].values() if s['from']<=n and not (s.get('to') and s['to']<n))
if tot!=e['power_end']:bad.append(f"3 + gear + skills = {tot}, but power_end is {e['power_end']}")
slots=[C['gear'][g]['slot'] for g in e['gear_on'] if g in C['gear']]
if len(slots)!=len(set(slots)):bad.append('two items in one slot')
for l in json.load(open('script.json'))['lines']:
    if l[1] not in C['voices']:bad.append(f'line {l[0]}: speaker {l[1]} has no fixed voice')
try:used=json.load(open('voices_used.json'))
except FileNotFoundError:used=None;bad.append('voices_used.json missing: write {"T":"voice id",...} for the voices you really recorded with')
for w,i in(used or{}).items():
    if C['voices'].get(w,{}).get('id')!=i:bad.append(f'{w} was recorded with the wrong voice')
E=json.load(open('ev.json'))
if E.get('END_K')!=e['counter_end']:bad.append(f"screen counter ends on {E.get('END_K')}, should be {e['counter_end']}")
if E.get('END_P')!=e['power_end']:bad.append(f"screen power ends on {E.get('END_P')}, should be {e['power_end']}")
if f'window.FLOOR={n};' not in open('shots.js').read() and n>1:bad.append(f'shots.js must set window.FLOOR={n};')
print('\n'.join('PROBLEM: '+b for b in bad) or f'Episode {n} follows on correctly.');sys.exit(bool(bad))
