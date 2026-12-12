import sys,json,math; sys.path.insert(0,'/home/claude/mont')
from engine import *
P=lambda n:'/home/claude/mont/prep/'+n+'.jpg'
G=lambda n:'/home/claude/gen/vid_'+n+'.mp4'
RP=lambda n:'/home/claude/rp/'+n+'.mp4'
# shot builders: return (weight, fn(u,d)->frame)
def arc(n,move='in',lab=None,colour=False,cnt=None,w=1.0,seed=None):
    sd=seed if seed is not None else (sum(map(ord,n))%9+1)
    def f(u,d):
        im=arc_frame(P(n),u,d,move,colour,sd)
        if lab: im=over(im,label(lab),ease(u/0.4))
        if cnt: im=counter(im,u-0.5,*cnt)
        return im
    return (w,f)
def clp(path,lab=None,w=1.0,intro=None):
    def f(u,d):
        if intro:
            if u<1.3: return over(arc_frame(P(intro),u,1.3,'in'),label('Real photograph'),ease(u/0.3))
            if u<2.2: return ink_wipe(arc_frame(P(intro),1.3,1.3,'in'),clip_frame(path,0,d-2.2),ease((u-1.3)/0.9))
            u2=u-2.2; im=clip_frame(path,u2,max(d-2.2,0.5))
        else: im=clip_frame(path,u,d)
        if lab: im=over(im,label(lab),ease(u/0.4))
        return im
    return (w,f)
def counter(img,u,n,suffix='',prefix='',dur=1.0,pos=(110,110)):
    if u<0: return img
    v=int(n*ease(u/dur)); s=1+0.4*math.exp(-6*u)*abs(math.cos(9*u))
    return over(img,text_rgba(f'{prefix}{v:,}{suffix}',140,(178,34,26)),min(1,u/0.1),pos,s)
def card(title,sub='',dark=False,w=1.0):
    ts=128
    while font(FS,ts).getlength(title)>1640: ts-=6
    T=text_rgba(title,ts,(236,226,204) if dark else (30,28,25),FS,None); S=text_rgba(sub,min(90,int(90*1500/max(1,font(FC,90).getlength(sub)))),(236,226,204) if dark else (60,50,40),FC,None) if sub else None
    def f(u,d):
        im=zoom(DARK if dark else PAPER,1+0.03*u/d)
        k=ease(u/1.0); t=T.copy(); t[:, int(t.shape[1]*k):,3]=0
        im=over(im,t,1,(W//2,H//2-60),1,True)
        if S is not None: im=over(im,S,ease((u-0.8)/0.6),(W//2,H//2+90),1,True)
        return im
    return (w,f)
def txt(s,w=1.0,dark=True): return card(s,'',dark,w)
def clock(tstr,sub='',w=1.0,big=False):
    st=stamp(tstr,sub)
    hh,mm=None,None
    if ':' in tstr:
        hh,mm=map(int,tstr.split()[0].split(':')); pm='PM' in tstr; hh=hh%12+(12 if pm else 0)
    def f(u,d):
        im=zoom(PAPER,1+0.04*u/d)
        if hh is not None:
            c=(W//2-360,H//2); R=300; cv2.circle(im,c,R,(40,38,35),6,cv2.LINE_AA); cv2.circle(im,c,R-18,(90,85,80),2,cv2.LINE_AA)
            for i in range(12):
                a=i/12*2*math.pi; cv2.line(im,(int(c[0]+math.sin(a)*(R-40)),int(c[1]-math.cos(a)*(R-40))),(int(c[0]+math.sin(a)*(R-10)),int(c[1]-math.cos(a)*(R-10))),(40,38,35),5,cv2.LINE_AA)
            k=eio(u/min(d,1.6)); tot=(hh*60+mm); m=lerp(tot-90,tot,k)
            am=(m%60)/60*2*math.pi; ah=(m/60%12)/12*2*math.pi
            cv2.line(im,c,(int(c[0]+math.sin(ah)*170),int(c[1]-math.cos(ah)*170)),(30,28,25),14,cv2.LINE_AA)
            cv2.line(im,c,(int(c[0]+math.sin(am)*250),int(c[1]-math.cos(am)*250)),(30,28,25),8,cv2.LINE_AA)
            cv2.circle(im,c,14,(26,34,178),-1,cv2.LINE_AA)
            return slam(im,st,u-0.9,(W//2+330,H//2))
        return slam(im,st,u-0.2,(W//2,H//2))
    return (w,f)
def globe_shot(lat0,lon0,R0,R1,rings=None,pins=(),w=1.0,cnt=None,title=None,veil=False):
    def f(u,d):
        k=eio(u/d); R=lerp(R0,R1,k); lo=lon0+6*k; im=globe(lat0,lo,R)
        if veil:
            for i in range(14): im=ring(im,i*6*ease(u/d),lat0,lo,R,(120,120,130),22,0.18)
        if rings:
            sp,maxd,n=rings
            for i in range(n):
                dd=(u*sp-i*12)
                if 0<dd<maxd: im=ring(im,dd,lat0,lo,R,(30,40,180),6,max(0.2,1-dd/maxd*0.7))
        for p in pins: im=pin(im,p[0],p[1],lat0,lo,R,p[2])
        if cnt: im=counter(im,u-0.4,*cnt)
        if title: im=over(im,text_rgba(title,88,(236,226,204),FC,None),ease(u/0.6),(W//2,110),1,True)
        return im
    return (w,f)
def bars(items,unit='',title='',w=1.0):
    mx=max(v for _,v,_ in items)
    def f(u,d):
        im=zoom(PAPER,1+0.03*u/d); n=len(items); bw=260; gap=(W-n*bw)//(n+1); base=H-170
        if title: im=over(im,text_rgba(title,76,(30,28,25),FC,None),ease(u/0.4),(W//2,90),1,True)
        for i,(lab,v,col) in enumerate(items):
            k=ease((u-0.3-i*0.5)/1.0); h=int((H-420)*v/mx*k); x=gap+i*(bw+gap)
            if h>0:
                cv2.rectangle(im,(x,base-h),(x+bw,base),col,-1,cv2.LINE_AA); cv2.rectangle(im,(x,base-h),(x+bw,base),(30,28,25),4,cv2.LINE_AA)
            im=over(im,text_rgba(lab,56,(30,28,25),FC,None),ease((u-0.3-i*0.5)/0.4),(x+bw//2,base+55),1,True)
            if k>0.05: im=over(im,text_rgba(f'{v*k:,.0f}{unit}' if v>=10 else f'{v*k:.1f}{unit}',64,(30,28,25),FC),1,(x+bw//2,base-h-50),1,True)
        return im
    return (w,f)
RED=(40,50,175); INK=(70,65,60); BLUE=(160,120,80)
LON=(105.42); 
E={
0:[card('THE LOUDEST SOUND IN HISTORY','Krakatoa, minute by minute',True)],
1:[clp(G('rod1')),globe_shot(-15,80,420,470,pins=((-19.7,63.4,'Rodrigues'),))],
2:[clp(G('calm'))],
3:[clp(G('isl')),arc('ghost','in','What they imagined',colour=True)],
4:[txt('There is no ship.')],
5:[globe_shot(-12,85,430,430,rings=(9,40,1),pins=((-19.7,63.4,'Rodrigues'),(-6.1,105.42,'Krakatoa')),cnt=(4800,' km'))],
6:[arc('b01','out',colour=True),arc('cou','left','Real newspaper, 22 September 1883')],
7:[arc('map','in','Sunda Strait chart, 1883',colour=True),arc('ship','right','Real photograph  -  steamer in Batavia harbour'),clp(G('ship'))],
8:[clp(G('piek'),intro='piek')],
9:[clp(G('vil'))],
10:[card('PART 1','The Warning')],
11:[clock('20 MAY 1883')],
12:[arc('b06','in','Real photograph  -  Krakatoa, May 1883'),clp(G('b08'),intro='b08',w=1.5),arc('b07','up')],
13:[clp(G('log')),arc('b10','in','Real photograph  -  May 1883')],
14:[arc('b09','out')],
15:[txt('The most dangerous moment...',w=0.8),arc('hotel','in','Real photograph  -  Anjer Hotel, before 1883',w=1.2)],
16:[clock('19 JUNE 1883'),clp(G('fish'),w=1.5)],
17:[txt('Something much bigger is building.')],
18:[card('PART 2','Sunday, 26 August 1883')],
19:[clock('1:00 PM','SUNDAY 26 AUGUST'),clp(G('tek'),intro='tek',w=1.6)],
20:[clock('2:00 PM'),bars([('Airliner',10,INK),('Ash cloud',27,RED)],' km','How high?')],
21:[clp(G('dark')),clp(G('pum'))],
22:[clock('7:00 PM'),clp(G('wave1'),w=1.5)],
23:[clp(G('lamp'))],
24:[globe_shot(-6,105.4,2600,3000,rings=(6,6,3),pins=((-6.1,105.42,'Krakatoa'),))],
25:[clp(G('bat')),arc('jav1','up','Real newspaper, Java Bode 1883')],
26:[card('PART 3','Monday, 27 August  -  minute by minute')],
27:[clock('5:30 AM','MONDAY 27 AUGUST'),clp(G('tb'),w=1.6)],
28:[clock('6:44 AM'),globe_shot(-6,105.4,2600,2900,rings=(8,6,2),pins=((-6.1,105.42,'Danan'),))],
29:[clp(G('back')),clp(G('surge'))],
30:[clock('10:02 AM')],
31:[clp(G('lit'),intro='A_a2',w=1.6),bars([('Speed of sound',1235,INK),('Krakatoa blast',2575,RED)],' km/h'),bars([('Airliner',10,INK),('Ash',80,RED)],' km','Into the edge of space')],
32:[txt('Up to 21 cubic kilometres of rock'),arc('A_a8','left','Chart, 1883: before and after')],
33:[clp(G('gas'),w=1.5),arc('rs7','in','Pressure records, Royal Society 1888')],
34:[bars([('Jet engine, close',150,INK),('Krakatoa, 160 km away',172,RED)],' dB','How loud?')],
35:[clock('10:41 AM'),arc('rak','right','Real photograph  -  what is left of Rakata')],
36:[arc('prof','in','Krakatau after the collapse, Verbeek 1885',colour=True),arc('A_a8','right')],
37:[card('PART 4','The Waves')],
38:[arc('fort','in','Real photograph  -  Fort Anjer, 1883')],
39:[globe_shot(-6,105.4,2600,2300,rings=(5,7,4),pins=((-6.1,105.42,'Krakatoa'),))],
40:[clp(G('lou1')),clp(G('lou2')),clp(G('lou3'))],
41:[arc('hotel2','in','Real photograph  -  Anjer Hotel, after',w=1.2),arc('hotel','out','before',w=0.8)],
42:[bars([('12-storey building',37,INK),('Wave at Banten',41,BLUE)],' m','Up to 37-41 metres'),arc('oever','left','Real photograph  -  Merak shore')],
43:[arc('A_a14','in','Real photograph  -  Fort Anjer cannons',cnt=(165,' villages')),arc('A_a11','out','Real photograph  -  coral block thrown ashore'),clp(RP('v3'),'Merak, Java',intro='A_a5'),arc('A_a12','right','Real photograph  -  Merak after the waves'),clp(RP('v2'),'Boiler of the steamship Berouw, carried inland',intro='A_a4')],
44:[arc('post','in','Real photograph  -  where Anjer post office stood',cnt=(36417,' people')),arc('kraan','left','Real photograph  -  Merak cranes')],
45:[globe_shot(-5,80,470,470,rings=(10,150,3),pins=((6.9,79.9,'Sri Lanka'),(21.3,-157.8,'Hawaii'),(-33,-71.6,'South America')))],
46:[card('PART 5','The Sound That Circled the Earth')],
47:[clock('10:02 AM')],
48:[globe_shot(-6,105,470,470,rings=(8,120,1),pins=((-6.1,105.42,'Krakatoa'),),cnt=(1086,' km/h'))],
49:[globe_shot(-15,95,450,450,pins=((-31.95,115.86,'Perth  3,110 km'),(-19.7,63.4,'Rodrigues  4,800 km'))),clp(G('perth'))],
50:[txt('Too quiet to hear...')],
51:[arc('rs7','in','Barograph records, Royal Society 1888'),clp(G('baro'))],
52:[arc('rs7','deep')],
53:[globe_shot(10,30,470,470,rings=(30,180,7),title='7 passes in 5 days')],
54:[globe_shot(10,-20,470,470,rings=(36,180,4),title='3.5 times around the Earth')],
55:[card('PART 6','The Sky Turns Red')],
56:[arc('laan','in','Real photograph  -  Anjer, after')],
57:[globe_shot(0,105,470,470,veil=True)],
58:[arc('A_a7','in','Sunset sketches, 1883',colour=True),clp(G('sky'))],
59:[clp(G('ny'),'New York, late 1883'),clp(G('fire'))],
60:[clp(G('moon'))],
61:[bars([('1883',0.0,INK),('Planet cooled by',0.6,BLUE)],' C','Global cooling'),txt('Back to normal only in 1888')],
62:[clp(G('fjord'))],
63:[arc('scream','in','Edvard Munch, The Scream, 1893',colour=True)],
64:[arc('scream','deep',colour=True)],
65:[card('PART 7','The Child of Krakatoa')],
66:[clp(G('empty'))],
67:[txt("But the volcano isn't finished.")],
68:[clock('DEC 1927'),clp(G('f27')),clp(G('k1928'),intro='k1928',w=1.4)],
69:[arc('obs','in','Real photograph  -  volcano watch post'),arc('ak1','in','Anak Krakatau from space',colour=True)],
70:[clock('22 DEC 2018'),arc('ts1','in','Sunda Strait tsunami, 2018',colour=True),arc('ts3','right',colour=True)],
71:[arc('ts2','in',colour=True,cnt=(400,'+ killed'))],
72:[arc('piek','in'),arc('b08','in'),arc('fort','left'),arc('rs7','right'),arc('scream','in',colour=True)],
73:[arc('ak1','deep',colour=True)],
74:[clp(G('rod2'),w=1.6),card('THE LOUDEST SOUND IN HISTORY','Sources and photo credits in the description',True)],
}
TL=json.load(open('/home/claude/tts/timeline.json'))
TOTAL=TL[-1]['end']+3.0
starts=[0.0]+[x['start']-(1.0 if x['kind']=='H' else 0.15) for x in TL[1:]]
SHOTS=[]
for p,x in enumerate(TL):
    a=starts[p]; b=starts[p+1] if p+1<len(TL) else TOTAL
    ws=sum(s[0] for s in E[p]); t=a
    for wgt,fn in E[p]:
        d=(b-a)*wgt/ws; SHOTS.append((t,t+d,fn,p)); t+=d
PART_START={x['i'] for x in TL if x['kind']=='H'}
def frame(t):
    i=max(j for j,s in enumerate(SHOTS) if s[0]<=t or j==0)
    a,b,fn,p=SHOTS[i]; img=fn(t-a,b-a)
    if i>0 and t-a<0.25:
        pa,pb,pf,pp=SHOTS[i-1]; prev=pf(pb-pa-0.001,pb-pa); k=(t-a)/0.25
        if p in PART_START and pp!=p: img=ink_wipe(prev,img,ease(k)) if t-a<0.25 else img
        else:
            bl=int(50*math.sin(math.pi*k))+1; img=cv2.blur(cv2.addWeighted(prev,1-ease(k),img,ease(k),0),(bl*2+1,1))
    if t<0.4: img=(img*ease(t/0.4)).astype(np.uint8)
    if t>TOTAL-1.2: img=(img*(1-ease((t-TOTAL+1.2)/1.2))).astype(np.uint8)
    return cv2.multiply(img,VIG,scale=1/255)
CUTS=[s[0] for s in SHOTS[1:]]
