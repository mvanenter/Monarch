import numpy as np
from PIL import Image
from scipy.ndimage import zoom
rng=np.random.default_rng(47)
h,w=3508,2481
t=rng.normal(0,4,(h,w))
for n in (32,130,650):
 t+=zoom(rng.normal(0,1.8,(n,n)),(h/n,w/n),order=1)
t-=6*(np.linspace(-1,1,w)**8+np.linspace(-1,1,h)[:,None]**8)
Image.fromarray(np.clip(t[:,:,None]+[242,233,213],0,255).astype('uint8')).save('Paper.jpg',quality=94,subsampling=0)
for f in ['Adult','Larva']:print(f,Image.open(f+'.png').size)
