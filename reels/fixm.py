import sys,json
f,j=sys.argv[1:3];s=open(f).read()
for a,b in json.load(open(j)):
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
open(f,'w').write(s)
