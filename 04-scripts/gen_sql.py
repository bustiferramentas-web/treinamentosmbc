import json,re,sys
sc=r'C:\Users\DELL\AppData\Local\Temp\claude\b649d1847094d6ab\352fd3fe-2f53-47e7-a6aa-7e901623dbd8\scratchpad'
ok=[n for n in json.load(open(sc+r'\aprovados.json')) if n not in (112,124)]
by={o['num']:o for o in json.load(open(sc+r'\review\treinos.json',encoding='utf8'))}
PROJ={'charles-franca':'003e6ba1-a31c-427d-a04d-bb136e7353ee','dr-ismael':'328e3fdf-9003-4824-8530-e714394d30cb','glay-souza':'4c77e583-4b0c-4b0c-96c7-7d4ab3bd7c89','icetortas':'1646aa6b-0c3e-46b2-b863-79e55277e94f','jorge-penna':'2f4128ac-c9df-4ab9-882b-02d0c818602b','monica-costa':'be12ce39-c6a5-4131-8045-deca65046075','pri-cavichi':'2a3ec3d6-85f3-4191-9783-4dbe2bc022f3'}
DUR=json.load(open(sc+r'\durs.json'))
AREA='62ef54d6-1fa7-412a-b79b-aaaf49e2545d'
def plain(t):
    t=t.replace('**','').replace('⚠️ ','Atenção: ').replace('⚠️','Atenção:').replace('⭐ ','').replace('⭐','')
    t=re.sub(r'(?<![\w*])\*(?!\s)([^*\n]+?)\*(?![\w*])',r'\1',t)
    return t.strip()
def secs(s):
    p=[int(x) for x in s.split(':')]
    return p[0]*60+p[1] if len(p)==2 else p[0]*3600+p[1]*60+p[2]
def dur(c):
    c=c or ''
    tot=0;found=False
    for a,b in re.findall(r'(\d{1,2}:\d{2}(?::\d{2})?)\s*(?:→|->|–|-)\s*(\d{1,2}:\d{2}(?::\d{2})?)',c):
        try:
            d=secs(b)-secs(a)
            if d>0: tot+=d;found=True
        except: pass
    return ('%dmin'%max(1,round(tot/60))) if found else None
def sqlq(s): return '$q$'+s+'$q$'
def stmt(n):
    o=by[n]
    d=DUR.get(str(n))
    d=('%dmin'%d) if d else None
    url='https://drive.google.com/file/d/%s/preview'%o['driveId']
    cte='t%d'%n
    s='%s as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values (%s,%s,%s,%s,%s,0,\'video\',%s,\'[]\'::jsonb) returning id),\n'%(cte,sqlq(o['titulo']),sqlq(o['descricao']),sqlq(plain(o['conteudo'])),sqlq(url),sqlq(url),("'%s'"%d if d else 'null'))
    s+='a%d as (insert into conteudo_areas(tipo,conteudo_id,area_id) select \'treinamento\',id,\'%s\' from %s)'%(n,AREA,cte)
    pid=PROJ.get(o['projeto_slug'])
    if pid: s+=',\np%d as (insert into conteudo_projetos(tipo,conteudo_id,projeto_id) select \'treinamento\',id,\'%s\' from %s)'%(n,pid,cte)
    return s
def batch(nums):
    return 'with '+',\n'.join(stmt(n) for n in nums)+'\nselect (select count(*) from treinamentos) total'
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    nums=ok[lo:hi]
    open(sc+r'\batch.sql','w',encoding='utf8').write(batch(nums))
    print(nums,len(open(sc+r'\batch.sql',encoding='utf8').read()))
    print([ (n,DUR.get(str(n)),by[n]['projeto_slug'],bool(by[n].get('driveId'))) for n in ok])
