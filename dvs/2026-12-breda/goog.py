from base import *
def cell(k,W,H,x0,y0,h):
    im=P[k];w=h*W/H
    x0=max(0,min(x0,im.shape[1]-w));y0=max(0,min(y0,im.shape[0]-h))
    return cv2.resize(im[int(y0):int(y0+h),int(x0):int(x0+w)],(W,H),interpolation=cv2.INTER_AREA)
for k in P: print(k,P[k].shape)
im=np.full((900,1200,3),255,np.uint8)
a=cell('1938',596,900,909-.331*2150,170,2150); b=cell('1942',596,900,840-.331*2150,250,2150)
im[:,:596]=a;im[:,604:]=b
Image.fromarray(im).save('google.jpg',quality=92)
Image.fromarray(np.hstack([cv2.resize(P[k],(450,600)) for k in P])).save('sheet.jpg')
