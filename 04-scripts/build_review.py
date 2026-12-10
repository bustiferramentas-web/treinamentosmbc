import json
d = json.load(open('treinos.json', encoding='utf8'))
dm = json.load(open('drive_map.json', encoding='utf8'))
ids = json.load(open('drive_ids.json'))
out = []
for o in d:
    k = str(o['num']); r = dict(o)
    r.pop('arquivo_md', None); r.pop('video', None) if False else None
    r['video'] = bool(o['video'])
    if k in dm: r['drivePasta'] = dm[k]['pasta']
    if k in ids: r['driveId'] = ids[k]
    out.append(r)
json.dump(out, open('review/treinos.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'com driveId:', sum(1 for r in out if r.get('driveId')))
