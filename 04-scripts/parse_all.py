import re, os, json, unicodedata, sys
ROOT = r"C:\Users\DELL\Downloads\certidemy-maker"
SP = r"C:\Users\DELL\AppData\Local\Temp\claude\b649d1847094d6ab\352fd3fe-2f53-47e7-a6aa-7e901623dbd8\scratchpad"
def norm(s):
    s = unicodedata.normalize('NFKD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
PROJ = {'jorge':'jorge-penna','charles':'charles-franca','glay':'glay-souza','ismael':'dr-ismael','mônica':'monica-costa','monica':'monica-costa','pri':'pri-cavichi','cláudia':'icetortas','claudia':'icetortas'}
out = []; problems = []
for n in range(1, 12):
    lote = f"Lote {n}"; md = os.path.join(ROOT, lote, f"Descrição dos treinamentos - {lote}.md")
    txt = open(md, encoding='utf8').read().replace('\r\n', '\n')
    vids = {norm(os.path.splitext(f)[0]): f for f in os.listdir(os.path.join(ROOT, lote, 'Vídeos'))} if os.path.isdir(os.path.join(ROOT, lote, 'Vídeos')) else {}
    blocks = re.split(r'\n(?=## Treinamento )', txt)[1:]
    for b in blocks:
        b = re.split(r'\n---\n|\n## (?!Treinamento)', b)[0]
        m = re.match(r'## Treinamento (\d+) — (.+)', b)
        num, titulo = int(m.group(1)), m.group(2).strip()
        def fld(name):
            mm = re.search(r'^\*\*' + name + r'[^*]*:\*\*\s*(.*)$', b, re.M); return mm.group(1).strip() if mm else ''
        arq = re.sub(r'[`]', '', fld('Arquivo de vídeo')); arq = arq.split('/')[-1]
        fonte = fld('Fonte') or fld('Fontes'); corte = fld('Corte'); pos = fld('Posição'); proj = fld('Projeto'); desc = fld('Descrição curta')
        i = b.find('**Conteúdo / notas**'); cont = b[i + len('**Conteúdo / notas**'):].strip() if i >= 0 else ''
        # extras (intro opcional etc.)
        extras = '\n'.join(re.findall(r'^\*\*(?:Intro opcional|Edição|Obs|Observação)[^\n]*$', b, re.M))
        vf = None
        if arq:
            k = norm(os.path.splitext(arq)[0])
            vf = vids.get(k)
            if not vf:
                c = [f for kk, f in vids.items() if kk.startswith(k[:40]) or k.startswith(kk[:40])]
                vf = c[0] if len(c) == 1 else None
        if not vf: problems.append((num, titulo, arq))
        p0 = proj.split('·')[0].strip(); pfn = proj.split('·')[1].strip() if '·' in proj else ''
        key = re.sub(r'\(.*?\)', '', p0).strip().lower()
        slug = PROJ.get(key)
        out.append(dict(num=num, lote=lote, titulo=titulo, video=(os.path.join(lote, 'Vídeos', vf) if vf else None), arquivo_md=arq, fonte=fonte, corte=corte, posicao=pos, projeto_raw=proj, projeto_slug=slug, funcao=pfn, descricao=desc, conteudo=cont, extras=extras))
json.dump(out, open(os.path.join(SP, 'treinos.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(out), 'treinamentos;', sum(1 for o in out if o['video']), 'com vídeo')
for p in problems: print('SEM VÍDEO', p)
nums = [o['num'] for o in out]; print('faltam números:', sorted(set(range(51, 259)) - set(nums)), 'duplicados:', [x for x in set(nums) if nums.count(x) > 1])
