"""python3 kit/chk.py NN : finds word numbers and line names in epNN/shots.js that do not exist, before building"""
import re,json,sys
for n in sys.argv[1:]:
    L={l['id']:len(l['words']) for l in json.load(open(f'ep{n}/lines.json'))['lines']};s=open(f'ep{n}/shots.js').read()
    for i,k in re.findall(r"\bw\('(\w+)',(\d+)\)",s):
        if i not in L or int(k)>=L[i]:print(n,'BAD word',i,k,'max',L.get(i,0)-1)
    for i in set(re.findall(r"\b[AZ]\.(\w+)",s)):
        if i not in L:print(n,'BAD line',i)
    K=set(re.findall(r"(?:const |,)([A-Za-z_][A-Za-z0-9_]*)=(?=[^=])",'\n'.join(l for l in (open('kit/lib.js').read()+open('kit/life.js').read()+open('kit/tail.js').read()+open('kit/more.js').read()).split('\n') if re.match(r'(const|let) ',l))))
    top=re.findall(r"^(?:const|function) .*",s,re.M);U=set(re.findall(r"^const ([A-Za-z_]\w*)",s,re.M))|set(re.findall(r"(?:^const [^\n]*?|,)([A-Z][A-Z0-9]{1,5})=",'\n'.join(top[:3])))
    for u in U&{'HS','HC','SP','CB','CH','ST','LP','B1','B2','CO','TAU','PI','K','G','W','H','X','P','S2','AR','AL','WT','WH','KIND','FANS','COL','COL2','HIST','REAL','RECN','TT','CALLS'}:print(n,'NAME TAKEN',u)
