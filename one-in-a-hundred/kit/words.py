import json,sys
for l in json.load(open('lines.json'))['lines']:print(l['id'],l['w'],round(l['e']-l['s'],1),' '.join(f"{w[0]}@{w[1]-l['s']:.1f}" for w in l['words']))
