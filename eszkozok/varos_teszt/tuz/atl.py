import numpy as np
from PIL import Image
def L(f,X,Y,x0,x1,y1): return np.fromfile(f,'<f4').reshape(-1,Y,X)[:,:y1,x0:x1][:,::-1]
def kesz(a,g,alj,W,H,ny,ki):
    a=a.copy(); n,h,w=a.shape; y=np.arange(h)[::-1]/h                      # y: 0 az alján
    a*=np.clip((y-alj[0])/(alj[1]-alj[0]),0,1)[None,:,None]**1.2
    ex=np.minimum(np.arange(w),np.arange(w)[::-1])/w; a*=np.clip(ex/.05,0,1)[None,None,:]; a*=np.clip((1-y)/.10,0,1)[None,:,None]
    a=1-np.exp(-a*g); m=64; k=n-m
    for i in range(k): t=(i+1)/(k+1); a[i]=a[i]*t+a[m+i]*(1-t)          # varrat nélküli kör
    a=a[:m]; sor=m//ny; o=np.zeros((sor*H,ny*W),'uint8')
    for i in range(m): im=Image.fromarray((np.sqrt(a[i])*255).astype('uint8')).resize((W,H),Image.LANCZOS); o[(i//ny)*H:(i//ny+1)*H,(i%ny)*W:(i%ny+1)*W]=im
    Image.fromarray(o).save(ki,quality=80,optimize=True); print(ki,o.shape)
kesz(L('h.raw',184,150,14,172,150),20,(.045,.115),240,224,8,'tuz.jpg')
kesz(L('t.raw',64,96,8,56,96),42,(.03,.13),64,128,16,'faklya.jpg')
