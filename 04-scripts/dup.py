import json,re,math,collections
d=json.load(open('review/treinos.json',encoding='utf8'))
stop=set('de a o que e do da em um para com não uma os no se na por mais as dos como mas ao ele das à seu sua ou quando muito nos já eu também só pelo pela até isso ela entre depois sem mesmo aos ter seus quem nas me esse eles você essa num nem suas meu às minha numa pelos elas qual nós lhe deles essas esses pelas este dele tu te vocês vos lhes meus minhas teu tua teus tuas nosso nossa nossos nossas dela delas esta estes estas aquele aquela aqueles aquelas isto aquilo é são foi ser tem ter vai vão fazer faz pra tá aí então'.split())
def tok(t): return [w for w in re.findall(r'[a-zà-ú0-9]{3,}',t.lower()) if w not in stop]
docs=[]
for o in d:
    t=(o['titulo']+' ')*3+(o.get('descricao') or '')*2+' '+(o.get('conteudo') or '')
    docs.append(collections.Counter(tok(t)))
df=collections.Counter(w for c in docs for w in c)
N=len(docs)
vec=[]
for c in docs:
    v={w:(1+math.log(n))*math.log(N/df[w]) for w,n in c.items()}
    nr=math.sqrt(sum(x*x for x in v.values())) or 1
    vec.append({w:x/nr for w,x in v.items()})
def date(o):
    m=re.search(r'(\d{4}-\d{2}-\d{2})',o.get('fonte') or ''); return m.group(1) if m else '?'
pairs=[]
for i in range(N):
    for j in range(i+1,N):
        a,b=vec[i],vec[j]
        if len(a)>len(b): a,b=b,a
        s=sum(x*b.get(w,0) for w,x in a.items())
        if s>=0.14: pairs.append((s,d[i]['num'],d[j]['num']))
pairs.sort(reverse=True)
by={o['num']:o for o in d}
out=[]
for s,a,b in pairs[:60]:
    out.append('%.2f  #%s (%s, %s) | #%s (%s, %s)\n    A: %s\n    B: %s'%(s,a,date(by[a]),by[a]['projeto_slug'],b,date(by[b]),by[b]['projeto_slug'],by[a]['titulo'],by[b]['titulo']))
open('dup.txt','w',encoding='utf8').write('\n'.join(out)); print(len(pairs))
json.dump([(round(s,3),a,b) for s,a,b in pairs],open('dup_pairs.json','w'))
