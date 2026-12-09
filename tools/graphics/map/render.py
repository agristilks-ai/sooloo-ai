import subprocess,threading,http.server,functools
from playwright.sync_api import sync_playwright
s=http.server.ThreadingHTTPServer(('127.0.0.1',8150),functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/map'));threading.Thread(target=s.serve_forever,daemon=True).start()
f=subprocess.Popen('ffmpeg -v error -y -f image2pipe -framerate 30 -i - -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -movflags +faststart v2.mp4'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    g=p.chromium.launch(args=['--no-proxy-server']).new_page(viewport=dict(width=1080,height=1920));g.goto('http://127.0.0.1:8150/v2.html');g.wait_for_timeout(800)
    for i in range(180):
        t=i/30;g.evaluate(f'frame({t})');b=g.screenshot(type='jpeg',quality=95);f.stdin.write(b)
        if i in(30,75,120,165):open(f's{i}.jpg','wb').write(b)
f.stdin.close();f.wait()
