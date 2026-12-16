import shutil, urllib.parse
import urllib.request, os, json, time
ITEM='skies-of-arcadia-legends-hd-texture-pack-4x-upscaled-dds-v1'
os.makedirs('hd_pack',exist_ok=True)
d=json.load(urllib.request.urlopen(f'https://archive.org/metadata/{ITEM}',timeout=60))
files=[f['name'] for f in d['files'] if f['name'].endswith(('.7z','.zip'))]
files.sort(key=lambda n: 0 if n[0]!='0' or n[:2]!='06' else 1)
files=[f for f in files if not f.startswith('06_')]+[f for f in files if f.startswith('06_')]
for name in files:
    dest=os.path.join('hd_pack',name)
    url=f'https://archive.org/download/{ITEM}/{urllib.parse.quote(name)}'
    if os.path.exists(dest) and os.path.getsize(dest)>1000:
        print('skip',name,flush=True); continue
    print('GET',name,flush=True)
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url,timeout=120) as r, open(dest+'.part','wb') as o:
                shutil.copyfileobj(r,o,1<<22)
            os.replace(dest+'.part',dest); print('done',name,os.path.getsize(dest),flush=True); break
        except Exception as e:
            print('retry',attempt,e,flush=True); time.sleep(15)
print('ALL_DONE',flush=True)
