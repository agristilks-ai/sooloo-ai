import cv2, numpy as np, math, json, functools
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1920,1080,30
rng=np.random.default_rng(3)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def eio(x): x=min(max(x,0),1); return 0.5-0.5*math.cos(math.pi*x)
def lerp(a,b,k): return a+(b-a)*k
# paper
_p=np.zeros((H,W,3),np.float32); _p[:]=(178,212,232)
for s,a in [(300,9),(80,6)]:
    n=cv2.resize(rng.standard_normal((H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); _p+=n[...,None]*a
PAPER=np.clip(_p+rng.standard_normal((H,W,1)).astype(np.float32)*3,0,255).astype(np.uint8)
DARK=(PAPER*0.42).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W]; VIGF=(1-0.35*(((xx-W/2)/(W/1.25))**2+((yy-H/2)/(H/1.1))**2)).clip(0.6,1).astype(np.float32)[...,None]
VIG=np.repeat((VIGF*255).astype(np.uint8),3,2)
NOISE=cv2.resize(rng.random((H//24,W//24)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
NOISE2=cv2.resize(rng.random((H//14,W//14)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
DIST=np.sqrt(((xx-W/2)/W)**2+((yy-H/2)/H)**2).astype(np.float32)
FIELD=(DIST/DIST.max()*0.72+NOISE*0.2+NOISE2*0.08).astype(np.float32)
def ink_wipe(a,b,u):
    th=u*1.05; m=np.clip((th-FIELD)/0.04,0,1); e=np.clip(1-np.abs(th-FIELD)/0.03,0,1)*(u<0.98)
    o=a.astype(np.float32)*(1-m[...,None])+b.astype(np.float32)*m[...,None]; o*=1-0.75*e[...,None]; return o.clip(0,255).astype(np.uint8)
def cover(img,w=W,h=H):
    s=max(w/img.shape[1],h/img.shape[0]); r=cv2.resize(img,(round(img.shape[1]*s),round(img.shape[0]*s)),interpolation=cv2.INTER_CUBIC)
    y=(r.shape[0]-h)//2; x=(r.shape[1]-w)//2; return r[y:y+h,x:x+w]
def zoom(img,z,cx=0.5,cy=0.5):
    M=np.array([[z,0,(1-z)*W*cx],[0,z,(1-z)*H*cy]],np.float32); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def sharpen(img): b=cv2.GaussianBlur(img,(0,0),1.6); return cv2.addWeighted(img,1.5,b,-0.5,0)
FC='/root/.fonts/Caveat.ttf'; FS='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
@functools.lru_cache(64)
def font(p,s): return ImageFont.truetype(p,s)
def text_rgba(s,size=66,col=(30,28,25),fp=FC,halo=(236,226,204),hw=3):
    f=font(fp,size); bb=f.getbbox(s); im=Image.new('RGBA',(bb[2]+60,bb[3]+50),(0,0,0,0)); d=ImageDraw.Draw(im)
    if halo:
        for dx in range(-hw,hw+1,hw):
            for dy in range(-hw,hw+1,hw): d.text((30+dx,15+dy),s,font=f,fill=halo+(220,))
    d.text((30,15),s,font=f,fill=col+(255,)); return np.array(im)
@functools.lru_cache(128)
def label(s):
    f=font(FC,58); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); x,y=70,H-104
    bb=d.textbbox((x,y),s,font=f); d.rounded_rectangle((bb[0]-22,bb[1]-12,bb[2]+22,bb[3]+14),12,fill=(236,226,204,215)); d.text((x,y),s,font=f,fill=(30,28,25,255)); return np.array(im)
@functools.lru_cache(64)
def stamp(s,sub=''):
    f=font('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',64); f2=font('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf',30)
    w=int(max(f.getlength(s),f2.getlength(sub))+90); im=Image.new('RGBA',(w,200),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle((8,8,w-8,192),outline=(178,34,26,235),width=8); d.rectangle((22,22,w-22,178),outline=(178,34,26,170),width=3)
    d.text(((w-f.getlength(s))/2,40 if sub else 62),s,font=f,fill=(178,34,26,235))
    if sub: d.text(((w-f2.getlength(sub))/2,122),sub,font=f2,fill=(178,34,26,220))
    im=im.rotate(5,expand=True,resample=Image.BICUBIC); a=np.array(im)
    n=cv2.resize(rng.random((a.shape[0]//4,a.shape[1]//4)).astype(np.float32),(a.shape[1],a.shape[0])); a[...,3]=(a[...,3]*(0.65+0.35*n)).astype(np.uint8); return a
def over(img,rgba,alpha=1.0,pos=(0,0),scale=1.0,center=False):
    if alpha<=0.003: return img
    if scale!=1.0: rgba=cv2.resize(rgba,None,fx=scale,fy=scale,interpolation=cv2.INTER_LINEAR)
    h,w=rgba.shape[:2]; x,y=int(pos[0]),int(pos[1])
    if center: x-=w//2; y-=h//2
    x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return img
    r=rgba[y0-y:y1-y,x0-x:x1-x]; a=r[...,3:4].astype(np.float32)/255*min(alpha,1)
    img=img.copy(); roi=img[y0:y1,x0:x1].astype(np.float32); img[y0:y1,x0:x1]=(roi*(1-a)+r[...,2::-1].astype(np.float32)*a).astype(np.uint8); return img
def slam(img,rgba,u,pos,center=True):
    if u<0: return img
    s=1+0.9*math.exp(-9*u)*abs(math.cos(10*u)); return over(img,rgba,min(1,u/0.08),pos,s,center)
# ---------- desk prints (1.5x) ----------
S2=1.5; CW,CH=int(W*S2),int(H*S2)
def sepia(m):
    g=cv2.cvtColor(m,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    return (np.stack([g*0.78+0.10,g*0.88+0.08,g*0.95+0.04],-1)*255).clip(0,255).astype(np.uint8)
def torn_mask(h,w,seed):
    g=np.random.default_rng(seed); m=np.zeros((h,w),np.uint8); n=60
    def e(): return np.abs(np.cumsum(g.normal(0,3,n))*0.6+g.normal(0,2,n))
    pts=list(zip(np.linspace(0,w,n),e()))+list(zip(w-e(),np.linspace(0,h,n)))+list(zip(np.linspace(w,0,n),h-e()))+list(zip(e(),np.linspace(h,0,n)))
    cv2.fillPoly(m,[np.array(pts,np.int32)],255,cv2.LINE_AA); return m
@functools.lru_cache(6)
def desk(path,colour=False,seed=1):
    bg=np.zeros((CH,CW,3),np.float32); bg[:]=(110,138,160)
    n=cv2.resize(rng.standard_normal((10,18)).astype(np.float32),(CW,CH),interpolation=cv2.INTER_CUBIC); bg+=n[...,None]*10
    c=bg.clip(0,255).astype(np.uint8); m=cv2.imread(path)
    if not colour: m=sepia(m)
    s=min(CW*0.88/m.shape[1],CH*0.88/m.shape[0]); m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA)
    h,w=m.shape[:2]; b=12; pad=np.full((h+2*b,w+2*b,3),(205,228,240),np.uint8); pad[b:-b,b:-b]=m
    mk=torn_mask(h+2*b,w+2*b,seed); ang=(seed%5-2)*0.6
    M=cv2.getRotationMatrix2D(((w+2*b)/2,(h+2*b)/2),ang,1.0); M[0,2]+=CW/2-(w+2*b)/2; M[1,2]+=CH/2-(h+2*b)/2
    mw=cv2.warpAffine(mk,M,(CW,CH)); iw=cv2.warpAffine(pad,M,(CW,CH))
    sh=cv2.GaussianBlur(cv2.warpAffine(mw,np.float32([[1,0,12],[0,1,16]]),(CW,CH)),(0,0),14).astype(np.float32)[...,None]/255*0.42
    cf=c.astype(np.float32)*(1-sh); a=mw.astype(np.float32)[...,None]/255
    return (cf*(1-a)+iw*a).astype(np.uint8), (w/CW, h/CH)
def view(C,z,cx,cy):  # cx,cy in 0..1 of canvas; z=1 shows whole canvas
    s=z*W/CW; M=np.array([[s,0,W/2-s*cx*CW],[0,s,H/2-s*cy*CH]],np.float32)
    return cv2.warpAffine(C,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
MOVES={'in':((1.0,.5,.5),(1.25,.5,.48)),'out':((1.3,.5,.5),(1.02,.5,.5)),'left':((1.25,.58,.5),(1.25,.42,.5)),'right':((1.25,.42,.5),(1.25,.58,.5)),
       'up':((1.25,.5,.58),(1.3,.5,.42)),'down':((1.25,.5,.42),(1.3,.5,.58)),'deep':((1.3,.5,.5),(2.0,.5,.45))}
def arc_frame(path,u,d,move='in',colour=False,seed=1,fill=True):
    C,(fw,fh)=desk(path,colour,seed); a,b=MOVES[move]; k=eio(u/d)
    base=1/max(fw,fh)*0.92 if fill else 1.0   # make the print fill the frame
    base=min(base,1/fh*0.98, 1/fw*1.25)
    return view(C,base*lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k))
# ---------- video clips ----------
@functools.lru_cache(3)
def clip(path):
    c=cv2.VideoCapture(path); fr=[]
    while True:
        ok,m=c.read()
        if not ok: break
        fr.append(m)
    return fr
def clip_frame(path,u,d,z0=1.06,z1=1.16):
    fr=clip(path); x=min(1,u/max(d,0.1))*(len(fr)-1); i=int(x); f=x-i; j=min(i+1,len(fr)-1)
    m=cv2.addWeighted(fr[i],1-f,fr[j],f,0) if f>0.02 else fr[i]
    h,w=m.shape[:2]; z=lerp(z0,z1,eio(u/d)); s=max(W/w,H/h)*z
    M=np.array([[s,0,W/2-s*w/2],[0,s,H/2-s*h/2]],np.float32)
    return cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
# ---------- globe ----------
EARTH=cv2.imread('/home/claude/mont/earth_ink.png'); EH,EW=EARTH.shape[:2]
K=(-6.10,105.42)
def ll2v(lat,lon):
    la,lo=math.radians(lat),math.radians(lon); return np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
def globe(lat0,lon0,R,cx=W/2,cy=H/2):
    hs=2; w,h=W//hs,H//hs; X=(np.arange(w)*hs-cx)/R; Y=(cy-np.arange(h)*hs)/R; X,Y=np.meshgrid(X,Y); rr=X*X+Y*Y; ins=rr<=1
    Z=np.sqrt(np.clip(1-rr,0,1)); la0,lo0=math.radians(lat0),math.radians(lon0)
    lat=np.arcsin(np.clip(Z*math.sin(la0)+Y*math.cos(la0),-1,1)); lon=lo0+np.arctan2(X,Z*math.cos(la0)-Y*math.sin(la0))
    mx=((np.degrees(lon)+180)%360)/360*EW; my=(90-np.degrees(lat))/180*EH
    g=cv2.remap(EARTH,mx.astype(np.float32),np.clip(my,0,EH-1).astype(np.float32),cv2.INTER_LINEAR)
    shade=(0.55+0.45*Z)[...,None]; g=(g*shade).astype(np.uint8)
    bg=cv2.resize(DARK,(w,h)); out=np.where(ins[...,None],g,bg); out=cv2.resize(out,(W,H),interpolation=cv2.INTER_LINEAR)
    cv2.circle(out,(int(cx),int(cy)),int(R),(60,70,80),3,cv2.LINE_AA)
    return out
def proj(lat,lon,lat0,lon0,R,cx=W/2,cy=H/2):
    la,lo,la0,lo0=map(math.radians,(lat,lon,lat0,lon0))
    cosc=math.sin(la0)*math.sin(la)+math.cos(la0)*math.cos(la)*math.cos(lo-lo0)
    x=R*math.cos(la)*math.sin(lo-lo0); y=R*(math.cos(la0)*math.sin(la)-math.sin(la0)*math.cos(la)*math.cos(lo-lo0))
    return (cx+x,cy-y,cosc>0)
def dest(lat,lon,d_deg,brg):
    la,lo,d,b=map(math.radians,(lat,lon,d_deg,brg))
    la2=math.asin(math.sin(la)*math.cos(d)+math.cos(la)*math.sin(d)*math.cos(b)); lo2=lo+math.atan2(math.sin(b)*math.sin(d)*math.cos(la),math.cos(d)-math.sin(la)*math.sin(la2))
    return math.degrees(la2),math.degrees(lo2)
def ring(img,d_deg,lat0,lon0,R,col=(30,40,180),th=5,alpha=1.0,src=K):
    pts=[proj(*dest(src[0],src[1],d_deg,b),lat0,lon0,R) for b in np.linspace(0,360,241)]
    ov=img.copy(); seg=[]
    for x,y,v in pts+[(0,0,False)]:
        if v: seg.append((x,y))
        elif len(seg)>1: cv2.polylines(ov,[np.array(seg,np.int32)],False,col,th,cv2.LINE_AA); seg=[]
        else: seg=[]
    return cv2.addWeighted(img,1-alpha,ov,alpha,0)
def pin(img,lat,lon,lat0,lon0,R,txt,col=(30,40,180)):
    x,y,v=proj(lat,lon,lat0,lon0,R)
    if not v: return img
    cv2.circle(img,(int(x),int(y)),9,col,-1,cv2.LINE_AA); cv2.circle(img,(int(x),int(y)),14,(236,226,204),2,cv2.LINE_AA)
    return over(img,text_rgba(txt,54),1,(x+16,y-52))
