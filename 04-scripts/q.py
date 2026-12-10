import json,glob,collections
d=[json.load(open(f,encoding='utf8')) for f in glob.glob('dec/decisoes/*.json')]
t={o['num']:o for o in json.load(open('review/treinos.json',encoding='utf8'))}
c=collections.Counter(x.get('status') for x in d)
print(len(t),c)
dec={x['num']:x for x in d}
pend=[n for n in t if n not in dec]
print('sem decisao',len(pend),pend[:80])
print('com nota:')
for x in d:
    if x.get('nota'): print(x['num'],x['status'],x['nota'][:140].replace('\n',' '))
