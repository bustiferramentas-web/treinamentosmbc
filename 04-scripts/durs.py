import json,subprocess,os
dm=json.load(open('drive_map.json',encoding='utf8'));ok=json.load(open('aprovados.json'))
root=r'G:\Meu Drive\Treinamento   Produto & CS'
out={};miss=[]
for n in ok:
    m=dm.get(str(n))
    if not m: miss.append(n);continue
    p=os.path.join(root,m['pasta'],m['nome']) if m['pasta'] else os.path.join(root,m['nome'])
    if not os.path.isfile(p): miss.append(n);continue
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True)
    try: out[n]=max(1,round(float(r.stdout)/60))
    except: miss.append(n)
json.dump(out,open('durs.json','w'))
print(len(out),'ok; faltam',miss)
