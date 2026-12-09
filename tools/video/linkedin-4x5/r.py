import sys,subprocess,base64,functools,http.server,threading
from playwright.sync_api import sync_playwright
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8180),functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/v1'));threading.Thread(target=srv.serve_forever,daemon=True).start()
N=int(40.24*30);fs=[int(float(x)*30) for x in sys.argv[2:]] if sys.argv[1]=='s' else range(N)
with sync_playwright() as p:
    pg=p.chromium.launch(args=['--no-proxy-server']).new_page(viewport=dict(width=1080,height=1350));pg.on('pageerror',lambda e:print('ERR',e));pg.goto('http://127.0.0.1:8180/t.html')
    pg.evaluate("async()=>{await Promise.all(['700 50px C','50px A','50px P','800 40px F'].map(x=>document.fonts.load(x)));const L=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=s});window.E=await L('/end.jpg');window.CU=await L('/cut.png')}")
    ff=None
    if sys.argv[1]=='v':ff=subprocess.Popen('ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -i voice.wav -filter_complex "[1:a]apad=pad_dur=3.4[a]" -map 0:v -map [a] -t 40.24 -vf format=yuv420p -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k -movflags +faststart v2.mp4',shell=True,stdin=subprocess.PIPE)
    for f in fs:
        d=pg.evaluate("async f=>{const s=SRC(f);const L=x=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src=x});const im=await L('/fr/'+s.fr+'.jpg');if(s.b)im.b=await L('/bf/'+s.b+'.jpg');im.e=E;im.cu=CU;draw(f,im);return document.getElementById('c').toDataURL('image/jpeg',.94).split(',')[1]}",f)
        d=base64.b64decode(d)
        if ff:ff.stdin.write(d)
        else:open(f'st{f}.jpg','wb').write(d)
    if ff:ff.stdin.close();ff.wait()
