import sqlite3, os, json, shutil, glob, unicodedata
src = os.path.join(os.environ['LOCALAPPDATA'], 'Google', 'DriveFS', '105749015292339379893')
dst = os.path.join(os.environ['TEMP'], 'dfs'); os.makedirs(dst, exist_ok=True)
for f in glob.glob(os.path.join(src, 'metadata_sqlite_db*')): shutil.copy2(f, dst)
c = sqlite3.connect(os.path.join(dst, 'metadata_sqlite_db')); c.text_factory = lambda b: b.decode('utf8', 'replace')
rows = c.execute("select id,local_title,file_size,mime_type from items where mime_type like 'video/%' and trashed=0").fetchall()
nf = lambda s: unicodedata.normalize('NFC', s)
by = {}
for i, t, sz, m in rows: by.setdefault((nf(t), sz), []).append(i)
dm = json.load(open('drive_map.json', encoding='utf8'))
ok = 0; miss = []; amb = []
res = {}
for num, v in dm.items():
    k = (nf(v['nome']), v['tamanho'])
    ids = by.get(k, [])
    if len(ids) == 1: res[num] = ids[0]; ok += 1
    elif len(ids) > 1: amb.append((num, v['nome'], ids))
    else: miss.append((num, v['nome']))
json.dump(res, open('drive_ids.json', 'w'), indent=1)
print('com id', ok, 'sem id', len(miss), 'ambíguos', len(amb))
for m in miss[:8]: print('MISS', m)
for a in amb[:8]: print('AMB', a)
