python3 -c "
import json;d=json.load(open('/home/claude/reels/$1/lines.json'));print(d['len'])
for l in d['lines']:print(l['id'],round(l['s'],2),round(l['e'],2),' '.join(f'{i}:{w[0]}' for i,w in enumerate(l['words'])))"
