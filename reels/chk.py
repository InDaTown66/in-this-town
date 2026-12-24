import re,json,sys
for k in sys.argv[1:]:
    L={int(x['id']):len(x['words']) for x in json.load(open(k+'/lines.json'))['lines']};s=open(k+'/shots.js').read()
    for a,b in re.findall(r'WD\((\d+),(\d+)\)',s):
        if int(a) not in L or int(b)>=L[int(a)]:print(k,'WD',a,b,'max',L.get(int(a),0)-1)
    for a in re.findall(r'\b[AZ]\[(\d+)\]',s):
        if int(a) not in L:print(k,'A',a)
