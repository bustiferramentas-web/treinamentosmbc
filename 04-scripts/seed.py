import json,glob,re
d={}
for f in glob.glob('dec/decisoes/*.json'):
    x=json.load(open(f,encoding='utf8')); d[x['num']]=x
t=json.load(open('review/treinos.json',encoding='utf8'))
ok=set(json.load(open('aprovados.json')))-{112,124}
RE={87,88,89,99,125}
out=[]
for o in t:
    n=o['num']
    if n in ok: continue
    x=d.get(n,{})
    st='pendente'
    if x.get('status')=='no': st='regravar' if n in RE else 'reprovado'
    nota=x.get('nota') or ''
    out.append(dict(num=n,lote=o.get('lote'),titulo=o['titulo'],descricao=o.get('descricao'),conteudo_md=o.get('conteudo'),fonte=o.get('fonte'),corte=o.get('corte'),posicao=o.get('posicao'),projeto_slug=o.get('projeto_slug'),funcao=o.get('funcao'),tem_video=bool(o.get('video')),drive_id=o.get('driveId'),conferencia=o.get('conf') or [],status=st,nota=nota))
json.dump(out,open('seed_revisoes.json','w',encoding='utf8'),ensure_ascii=False)
import collections;print(len(out),collections.Counter(o['status'] for o in out),sum(len(json.dumps(o)) for o in out))
