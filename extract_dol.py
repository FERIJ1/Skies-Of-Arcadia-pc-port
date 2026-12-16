
import struct, hashlib, sys, re
def be32(b,o): return struct.unpack('>I', b[o:o+4])[0]
path=sys.argv[1]; out=sys.argv[2]
f=open(path,'rb'); head=f.read(0x10000)
dol_off=be32(head,0x420); fst_off=be32(head,0x424); fst_size=be32(head,0x428)
print('dol_off=0x%x fst_off=0x%x fst_size=0x%x'%(dol_off,fst_off,fst_size))
ids=[(m.start(),head[m.start():m.start()+6]) for m in re.finditer(rb'GEA[A-Z0-9]{3}',head)]
print('disc ids:',ids[:4])
f.seek(fst_off); fst=f.read(fst_size)
total=be32(fst,8)
print('entries',total)
ES=12; found=[]
for i in range(1,total):
    no,off,sz=struct.unpack('>III',fst[i*ES:(i+1)*ES])
    if no>>28: continue
    pool=ES*total+(no&0xFFFFFF)
    end=fst.find(b'\0',pool)
    name=fst[pool:end].decode('latin-1')
    if name.lower().endswith('main.dol') or name.lower().endswith('.dol'):
        found.append((name,off,sz))
print('dol entries:',found)
for name,off,sz in found:
    f.seek(off); data=f.read(sz)
    h=hashlib.sha256(data).hexdigest()
    print('EXTRACT %s off=%d size=%d sha256=%s'%(name,off,sz,h))
    open(out+'_main.dol','wb').write(data)
if dol_off:
    f.seek(dol_off-0x1c); hdr=f.read(0x200)
    best=0
    for base in (0,0x1c):
        s=0
        for i in range(11):
            o=be32(hdr,base+i*4); z=be32(hdr,0xAC-0x1c+base+i*4)
            if o and z and o<0x100000 and z<0x400000: s=max(s,o+z)
        for i in range(12):
            o=be32(hdr,base+0x2C+i*4); z=be32(hdr,0xD8-0x1c+base+i*4)
            if o and z and o<0x200000 and z<0x400000: s=max(s,o+z)
        best=max(best,s)
    print('boot dol est size',best)
    if 0x100000<best<0x800000:
        f.seek(dol_off); d=f.read(best)
        print('BOOTDOL sha256=%s size=%d'%(hashlib.sha256(d).hexdigest(),len(d)))
        open(out+'_boot.dol','wb').write(d)
