import json, os, re, shutil, sys
ROOT = r"C:\Users\DELL\Downloads\certidemy-maker"
DRIVE = r"G:\Meu Drive\Treinamento   Produto & CS"
d = json.load(open('treinos.json', encoding='utf8'))
def pasta(o):
    s = o['projeto_slug']
    m = {'jorge-penna':'Jorge Penna','charles-franca':'Charles França','glay-souza':'Glay Souza','dr-ismael':'Dr. Ismael','monica-costa':'Mônica Costa','pri-cavichi':'Pri Cavichi','icetortas':'IceTortas'}
    if s in m: return m[s]
    first = re.split(r'[/ (]', o['funcao'].lower())[0]
    return {'cs':'Suporte','ops':'Ops','produto':'Produto'}.get(first, '')
res = {}; seen = {}
for o in d:
    if not o['video']: continue
    sub = pasta(o); dest_dir = os.path.join(DRIVE, sub) if sub else DRIVE
    os.makedirs(dest_dir, exist_ok=True)
    src = os.path.join(ROOT, o['video']); name = os.path.basename(src)
    dest = os.path.join(dest_dir, name)
    if dest in seen: print('COLISÃO', o['num'], name); name = f"{o['num']} - {name}"; dest = os.path.join(dest_dir, name)
    seen[dest] = 1
    if not os.path.exists(dest) or os.path.getsize(dest) != os.path.getsize(src):
        shutil.copy2(src, dest)
    res[o['num']] = {'pasta': sub, 'nome': name, 'tamanho': os.path.getsize(src)}
    print(o['num'], sub or '(raiz)', name, flush=True)
json.dump(res, open('drive_map.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('FIM', len(res))
