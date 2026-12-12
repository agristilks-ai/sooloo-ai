import numpy as np, soundfile as sf, json, sys
from scipy.signal import butter, sosfilt
sys.path.insert(0,'/home/claude/mont')
SR=48000; rng=np.random.default_rng(1)
v,sr=sf.read('/home/claude/tts/narration.wav'); v=np.interp(np.arange(int(len(v)*SR/sr))/SR*sr,np.arange(len(v)),v)
TL=json.load(open('/home/claude/tts/timeline.json')); TOTAL=TL[-1]['end']+3.0; N=int(TOTAL*SR)
voice=np.zeros(N); voice[:len(v)]=v[:N]
t=np.arange(N)/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'lowpass',fs=SR,output='sos'),x)
# music: slow minor drone, chord changes per part
parts=[x['start'] for x in TL if x['kind']=='H']+[TOTAL]; roots=[55,49,46.25,41.2,43.65,55,49,55]
mus=np.zeros(N)
bounds=[0]+parts
for i in range(len(bounds)-1):
    a,b=int(bounds[i]*SR),int(bounds[i+1]*SR); f0=roots[i%len(roots)]; tt=t[a:b]
    env=np.clip((tt-tt[0])/3,0,1)*np.clip((tt[-1]-tt)/2,0,1)
    s=sum(amp*np.sin(2*np.pi*f0*m*tt+np.sin(tt*0.2*m)) for m,amp in [(1,1),(1.5,0.5),(2,0.35),(2.4,0.2),(3,0.12)])
    mus[a:b]+=s*env
mus=lp(mus,900)*0.02
# tension under part 3 (eruption) pulses
fx=np.zeros(N)
import edit
for c in edit.CUTS:
    L=int(0.3*SR); s=int((c-0.12)*SR); e=np.sin(np.linspace(0,np.pi,L))**3
    if s+L<N: fx[s:s+L]+=bp(rng.standard_normal(L),1500,7000)*e*0.025
booms=[TL[27]['start']+1.0,TL[28]['start']+1.0,TL[30]['start']+0.9,TL[30]['start']+1.3]
for bt in booms:
    L=int(3*SR); s=int(bt*SR); e=np.exp(-np.linspace(0,6,L))
    fx[s:s+L]+=(lp(rng.standard_normal(L),180)*1.2+np.sin(2*np.pi*42*np.arange(L)/SR))*e*0.35
duck=1-0.45*np.convolve((np.abs(voice)>0.02).astype(float),np.ones(SR//4)/(SR//4),'same').clip(0,1)
mix=voice+mus*duck+fx; mix*=np.clip((TOTAL-t)/1.5,0,1)
sf.write('mix.wav',np.stack([mix,mix],1)*0.9,SR)
print('ok',round(TOTAL,1))
