import os,re,cv2,numpy as np,math,sys
sys.path.insert(0,'/home/claude/gfx')
import gfxgen as G
TJ="document.querySelectorAll('html,body,[data-composition-id],#root,.stage').forEach(e=>{e.style.background='transparent';e.style.backgroundImage='none'});var b=document.getElementById('sf-bg');if(b)b.style.display='none'"
REG=G.REG; LI=REG+'/_li'; O='/home/claude/li'; RED='#d63a2b'; CREAM='#e9e4d8'
def bg_barents():
    i=cv2.imread(O+'/b2.jpg'); h,w=i.shape[:2]; i=i[int(h*0.12):int(h*0.12)+int(w*9/16),:]; i=cv2.resize(i,(1920,1080))
    i=cv2.convertScaleAbs(i,alpha=0.55,beta=-12); b,g,r=cv2.split(i); i=cv2.merge([cv2.add(b,10),g,cv2.subtract(r,8)])
    y,x=np.mgrid[0:1080,0:1920]; v=1-0.55*(((x-960)/1100)**2+((y-540)/700)**2); return (i*np.clip(v,0.25,1)[...,None]).astype(np.uint8)
def comp(bg,fg_png):
    f=cv2.imread(fg_png,cv2.IMREAD_UNCHANGED)
    if f.ndim<3 or f.shape[2]<4: return f[...,:3] if f.ndim==3 else bg
    a=f[...,3:4]/255.0; return (bg*(1-a)+f[...,:3]*a).astype(np.uint8)
def last(d): return sorted(os.listdir(d))[-1]
# F1 clock + kicker over satellite
sf=G.render('blocks/split-flap-board/split-flap-board.html','li_f1clock',0.04,transparent=True,js=TJ,at=3.5,vars={'boardText':'11:28:27','cellCount':8,'flapAlphabet':' 0123456789:','flipDuration':0.05,'cellStagger':0.02})
s=open(REG+'/blocks/lt-kicker-name/lt-kicker-name.html').read().replace('#46e5b7',RED).replace('color: #141518',f'color: {CREAM}')
s=s.replace('>Episode 47<','>SATURDAY · 12 AUGUST 2000<').replace('>Maya Chen<','>BARENTS SEA<'); open(LI+'/lt1.html','w').write(s)
lt=G.render('_li/lt1.html','li_f1lt',0.04,transparent=True,js=TJ,at=3.0)
bg=bg_barents(); im=comp(bg,sf+'/'+last(sf)); im=comp(im,lt+'/'+last(lt)); cv2.imwrite(O+'/F1.jpg',im)
# F2 seismogram
n=400; rng=np.random.default_rng(3); ser=rng.normal(0,0.012,n)
for c,amp,wd in ((110,0.3,10),(290,1.0,30)):
    k=np.arange(n)-c; ser+=np.where(k>=0,amp*np.exp(-k/wd)*np.sin(k*0.9),0)
o=open(REG+'/blocks/oscilloscope-trace/oscilloscope-trace.html').read()
o=o.replace('<div class="os-title">OSCILLOSCOPE</div>','<div class="os-title">SEISMOGRAPH</div><div class="os-row"><span>STATION</span><span>NORSAR · NORWAY</span></div><div class="os-row"><span>DATE</span><span>12 AUG 2000</span></div><div class="os-row"><span>EVENT 1</span><span>07:28:27 GMT · M1.5</span></div><div class="os-row"><span>EVENT 2</span><span>07:30:42 GMT · M3.5</span></div><div class="os-row"><span>GAP</span><span>2 MIN 15 S</span></div><div style="display:none">')
o=o.replace('<div class="os-note" id="os-r-note"></div>','<div class="os-note" id="os-r-note"></div></div>')
open(REG+'/blocks/oscilloscope-trace/_li_seis.html','w').write(o)
os_=G.render('blocks/oscilloscope-trace/_li_seis.html','li_f2',0.04,at=0.995,vars={'waveform':'data','dataSeries':','.join(f'{v:.3f}' for v in ser),'phosphorColor':'#ff5a3c','amplitude':3.6,'persistenceMs':1000,'sweepRate':1,'frequency':1})
im=cv2.imread(os_+'/'+last(os_))
s=open(REG+'/blocks/lt-kicker-name/lt-kicker-name.html').read().replace('#46e5b7',RED).replace('color: #141518',f'color: {CREAM}')
s=s.replace('>Episode 47<','>NORSAR SEISMIC ARRAY · NORWAY<').replace('>Maya Chen<','>11:28:27 → 11:30:42<'); open(LI+'/lt2.html','w').write(s)
lt=G.render('_li/lt2.html','li_f2lt',0.04,transparent=True,js=TJ,at=3.0); cv2.imwrite(O+'/F2.jpg',im)
# F5 handwriting
s=open(REG+'/blocks/hw-write-title/hw-write-title.html').read().replace('text: "write it on"','text: "too dark to write here"').replace('fontSize: 170','fontSize: 120').replace('#ffb020','#d63a2b')
open(REG+'/blocks/hw-write-title/_li_note.html','w').write(s)
hw=G.render('blocks/hw-write-title/_li_note.html','li_f5',0.04,transparent=True,js=TJ,at=5.5)
paper=np.full((1080,1920,3),(26,22,20),np.uint8); paper=cv2.add(paper,(rng.normal(0,6,(1080,1920,1))).clip(0,40).astype(np.uint8).repeat(3,2))
for yy in range(250,1000,70): cv2.line(paper,(200,yy),(1720,yy),(48,52,60),1,cv2.LINE_AA)
im=comp(paper,hw+'/'+last(hw)); cv2.putText(im,'15:15',(220,200),cv2.FONT_HERSHEY_SIMPLEX,1.2,(200,205,215),2,cv2.LINE_AA); cv2.imwrite(O+'/F5.jpg',im)
print('ok')

# F3 map
import kr_templates as K, li_map
K.LON0,K.LON1,K.LAT0,K.LAT1=0,62,77,65
li_map.make_map(0,62,77,65,K.KR+'/assets/inkmap_li.png')
K.RED=RED
rel=K.flight('li',(69.617,37.583,'Kursk','108 M DOWN'),(69.53,25.5,'Norway','SEISMIC ARRAY'),'11:28:27 · 12 August 2000','KURSK','NORWAY','Recorded by Norwegian seismic arrays','RECORDED')
h=open(REG+'/'+rel).read().replace('assets/inkmap.png','assets/inkmap_li.png')
h=h.replace('</style>','.title-stack,.pin-label,.attribution{background:rgba(8,11,14,.78)!important;color:#e9e4d8!important;border:1px solid rgba(233,228,216,.15)} .headline,.pin-label,.eyebrow,.route-meta{color:#e9e4d8!important} .pin-label span{color:#8fb0c4!important} .landing-badge{background:#d63a2b!important;color:#fff!important} .soft-ocean{display:none}</style>',1).replace('Map based on NASA Visible Earth','Coastlines: NOAA GLOBE')
open(REG+'/'+rel,'w').write(h)
fm=G.render(rel,'li_f3',0.04,at=4.6); cv2.imwrite(O+'/F3.jpg',cv2.imread(fm+'/'+last(fm)))
# F4 compartments
segs=''
for i in range(9):
    x=170+i*176; col={0:'#5a1410',1:'#4a1512',2:'#3d1714'}.get(i,'#1b2128'); st='#d63a2b' if i<3 else ('#e9e4d8' if i==8 else '#5d6b78')
    segs+=f'<rect x="{x}" y="0" width="170" height="200" rx="{60 if i in (0,8) else 6}" fill="{col}" stroke="{st}" stroke-width="{4 if i in (0,1,2,8) else 2}"/>'
    segs+=f'<text x="{x+85}" y="120" text-anchor="middle" font-family="Space Mono" font-size="54" fill="{st}">{i+1}</text>'
html=f'''<html><head><meta charset="utf-8"></head><body style="margin:0;width:1920px;height:1080px;background:radial-gradient(90% 70% at 50% 45%,#141a21,#06080a);overflow:hidden">
<div style="position:absolute;left:170px;top:150px;font-family:'Archivo Black';font-size:96px;color:#e9e4d8;letter-spacing:2px">COMPARTMENT NINE</div>
<div style="position:absolute;left:174px;top:270px;font-family:'Space Mono';font-size:30px;color:#8fb0c4;letter-spacing:4px">23 MEN · THE LAST ROOM IN THE BOAT · 13:15</div>
<svg style="position:absolute;left:0;top:450px" width="1920" height="420"><g transform="translate(0,40)"><rect x="150" y="-22" width="1626" height="244" rx="122" fill="#0b0f13" stroke="#3a4652" stroke-width="3"/><rect x="760" y="-70" width="260" height="56" rx="14" fill="#0b0f13" stroke="#3a4652" stroke-width="3"/>{segs}
<rect x="1578" y="-4" width="178" height="208" rx="64" fill="none" stroke="#fff3d6" stroke-width="2" opacity=".5" style="filter:drop-shadow(0 0 22px #ffe2a0)"/>
<path d="M1060 250 L1560 250" stroke="#e9e4d8" stroke-width="3" stroke-dasharray="14 12" marker-end="url(#a)"/>
<defs><marker id="a" markerWidth="14" markerHeight="14" refX="10" refY="7" orient="auto"><path d="M0 0 L14 7 L0 14z" fill="#e9e4d8"/></marker></defs>
<text x="1310" y="300" text-anchor="middle" font-family="Space Mono" font-size="26" fill="#e9e4d8">survivors from 6, 7 and 8 move aft</text>
<text x="425" y="250" text-anchor="middle" font-family="Space Mono" font-size="26" fill="#d63a2b" letter-spacing="3">DESTROYED</text>
<text x="1667" y="-20" text-anchor="middle" font-family="Space Mono" font-size="24" fill="#fff3d6" letter-spacing="3">ESCAPE HATCH</text>
</g></svg></body></html>'''
open(LI+'/comp9.html','w').write(html); c9=G.render('_li/comp9.html','li_f4',0.04,at=0); cv2.imwrite(O+'/F4.jpg',cv2.imread(c9+'/'+last(c9)))
print('ok2')
