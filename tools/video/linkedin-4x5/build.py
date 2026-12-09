import subprocess,json
A='/mnt/user-data/uploads/temp_video_1796824511683_1.mov'; B='/mnt/user-data/uploads/temp_video_1796824543832_1.mov'
E=[(A,0.33,10.9,1,0),(B,7.15,13.6,2,0),(B,16.4,17.6,1,0),(B,18.3,19.4,2,0),(B,19.95,22.1,1,0),(B,27.38,35.15,1,0),(B,39.55,44.2,2,0),(B,44.95,47.9,1,0)]
def run(c):subprocess.run(c,shell=True,check=True)
T=[];t=0
for i,(f,s,e,z,m) in enumerate(E):
    d=e-s
    if z==1: v="scale=1080:1920,crop=1080:1350:0:230"
    else: v="scale=1188:2112,crop=1080:1350:54:250"
    v+=",eq=brightness=0.035:gamma=1.12:saturation=1.04,fps=30,format=yuv420p"
    run(f'ffmpeg -v error -y -ss {s} -t {d} -i {f} -vf "{v}" -an -c:v libx264 -preset veryfast -crf 16 s{i}.mp4')
    af="highpass=f=80,afftdn=nf=-25"+(",volume=0" if m else "")+f",afade=t=in:d=0.03,afade=t=out:st={d-0.04}:d=0.04"
    run(f'ffmpeg -v error -y -ss {s} -t {d} -i {f} -vn -af "{af}" -ar 48000 -ac 2 s{i}.wav')
    T.append([round(t,3),round(t+d,3)]);t+=d
open('l.txt','w').write(''.join(f"file s{i}.mp4\n" for i in range(len(E))))
open('a.txt','w').write(''.join(f"file s{i}.wav\n" for i in range(len(E))))
run('ffmpeg -v error -y -f concat -i l.txt -c copy face.mp4')
run('ffmpeg -v error -y -f concat -i a.txt -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 voice.wav')
json.dump({'T':T,'D':t},open('tl.json','w'));print(T,t)
