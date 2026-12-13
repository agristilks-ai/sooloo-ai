import numpy as np, cv2
from global_land_mask import globe
def make_map(lon0,lon1,lat0,lat1,out,W=1920,H=1080,ss=2):
    lons=np.linspace(lon0,lon1,W*ss); lats=np.linspace(lat0,lat1,H*ss)
    LO,LA=np.meshgrid(lons,lats); m=globe.is_land(LA,LO).astype(np.uint8)
    edge=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))
    img=np.zeros((H*ss,W*ss,3),np.float32); img[:]=(18,14,10); img[m==1]=(43,34,26)
    glow=cv2.GaussianBlur(edge.astype(np.float32),(0,0),6*ss)[...,None]*np.array([140,110,70])*0.5
    img+=glow; img[edge==1]=(160,130,90)
    for g in range(int(np.ceil(lon0/5))*5,int(lon1)+1,5):
        x=int((g-lon0)/(lon1-lon0)*W*ss); img[:,x:x+1]=img[:,x:x+1]*0.7+np.array([60,50,40])*0.3
    for g in range(int(np.ceil(lat1/2))*2,int(lat0)+1,2):
        y=int((lat0-g)/(lat0-lat1)*H*ss); img[y:y+1]=img[y:y+1]*0.7+np.array([60,50,40])*0.3
    img=cv2.resize(img.clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA)
    yy,xx=np.mgrid[0:H,0:W]; v=1-0.45*(((xx-W/2)/(W*0.6))**2+((yy-H/2)/(H*0.65))**2)
    cv2.imwrite(out,(img*np.clip(v,0.4,1)[...,None]).astype(np.uint8))
