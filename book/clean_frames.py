import sys,glob,os,re,numpy as np
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
def crop_frames(a,thr=205,frac=0.6,bandf=.12):
    changed=True; log=[]
    while changed:
        changed=False; h,w=a.shape; d=a<thr
        for side in 'tblr':
            if side in 'tb':
                band=int(h*bandf); span=d[:,int(w*.2):int(w*.8)].mean(1)
                idx=range(band) if side=='t' else range(h-1,h-1-band,-1)
            else:
                band=int(w*bandf); span=d[int(h*.2):int(h*.8),:].mean(0)
                idx=range(band) if side=='l' else range(w-1,w-1-band,-1)
            hits=[i for i in idx if span[i]>frac]
            if hits:
                k=hits[-1]; log.append(side)
                if side=='t': a=a[k+6:]
                elif side=='b': a=a[:k-5]
                elif side=='l': a=a[:,k+6:]
                else: a=a[:,:k-5]
                changed=True; break
    return a,log
for f in sorted(glob.glob(src+'/*.jpg')):
    a=np.asarray(Image.open(f).convert('L'))
    a,log=crop_frames(a)
    a,log2=crop_frames(a,238,0.85,.04); log+=['/']+log2 if log2 else []
    name=os.path.basename(f).replace('#U2026','')
    Image.fromarray(a).save(os.path.join(dst,name),quality=95)
    if log: print(name,''.join(log),a.shape)
