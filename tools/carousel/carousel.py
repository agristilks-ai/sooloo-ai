"""TilksWeb Instagram carousel builder (1080x1350, dark + fire).

Usage in a deck script:
    import sys; sys.path.insert(0, 'tools/carousel'); from carousel import *
    build('2026-12-16-topic', [cover('BRAND','hook',img_path,'Image: @x on X'), text(...), lst(...), end(...)])
Writes WORK/<name>/01.jpg..NN.jpg (WORK defaults to /tmp/carousel, outside the public repo).
Needs: pip install playwright && playwright install chromium; npm i @phosphor-icons/core in ICON_ROOT.
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
FONTDIR = os.path.join(REPO, 'public', 'fonts')
WORK = os.environ.get('CAROUSEL_WORK', '/tmp/carousel')
ICON_ROOT = os.environ.get('ICON_ROOT', '/tmp/icons')
A = f'{ICON_ROOT}/node_modules/@phosphor-icons/core/assets'

def _icons():
    if not os.path.isdir(A):
        os.makedirs(ICON_ROOT, exist_ok=True)
        subprocess.run(['npm', 'i', '--silent', '@phosphor-icons/core'], cwd=ICON_ROOT, check=True)

def ic(n, size=48, color='#ff8a2b'):
    _icons()
    s = open(f'{A}/fill/{n}-fill.svg').read()
    return s.replace('<svg ', f'<svg width="{size}" height="{size}" fill="{color}" style="flex:none" ', 1)

def FOOT():
    return '<div class="foot"><span>@tilksweb</span><span class="save">' + ic('bookmark-simple', 30, '#a49c92') + 'save for later</span></div>'

def u(path):  # image path -> file URL
    return 'file://' + os.path.abspath(path)

def cover(brand, hook, image, credit):
    return f'<div class="slide cover"><div class="cimg" style="background-image:url({u(image)})"></div><div class="shade"></div><div class="ctext"><div class="brand">{brand}</div><h1>{hook}</h1></div><div class="credit">{credit}</div>{FOOT()}</div>'

def coverNum(brand, big, hook):
    return f'<div class="slide cover"><div class="glow"></div><div class="ctext top"><div class="brand">{brand}</div><div class="bignum">{big}</div><h1>{hook}</h1></div>{FOOT()}</div>'

def text(h, body, icon=None):
    i = f'<div class="ticon">{ic(icon, 72)}</div>' if icon else ''
    return f'<div class="slide">{i}<h2>{h}</h2><p class="body">{body}</p>{FOOT()}</div>'

def pics(h, images, cap, credit):
    p = ''.join(f'<div class="ph" style="background-image:url({u(x)})"></div>' for x in images)
    return f'<div class="slide"><h2 class="sm">{h}</h2><div class="phs">{p}</div><p class="cap">{cap}</p><div class="credit in">{credit}</div>{FOOT()}</div>'

def lst(h, items, src=''):
    r = ''.join(f'<div class="li">{ic(a, 48)}<span>{t}</span></div>' for a, t in items)
    s = f'<p class="src">{src}</p>' if src else ''
    return f'<div class="slide"><h2>{h}</h2><div class="lis">{r}</div>{s}{FOOT()}</div>'

def end(h, sub):
    return f'<div class="slide end"><div class="glow"></div><h2>{h}</h2><p class="endp">{sub}</p><div class="bm">{ic("bookmark-simple", 110)}<span>Save this for later</span></div>{FOOT()}</div>'

def build(name, slides):
    out = os.path.join(WORK, name); os.makedirs(out, exist_ok=True)
    css = open(os.path.join(HERE, 'style.css')).read().replace('FONTDIR', 'file://' + FONTDIR)
    html = os.path.join(out, 'index.html')
    open(html, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(slides)}</body></html>')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.goto('file://' + html); pg.wait_for_timeout(500)
        for i, el in enumerate(pg.query_selector_all('.slide'), 1):
            el.screenshot(path=os.path.join(out, f'{i:02d}.jpg'), type='jpeg', quality=92)
        b.close()
    print(out, len(slides), 'slides')
    return out

# ---- v2 slide types: show the real thing, not just text ----
def prompt(kick, h, msg, who='You'):
    """A chat box with the exact prompt someone types (use the real prompt from the source)."""
    return f'<div class="slide"><div class="kick">{kick}</div><h2 class="sm">{h}</h2><div class="chatbox"><div class="who"><span class="av"></span>{who}</div><div class="msg">{msg}<span class="caret"></span></div><div class="send"><span>Send</span></div></div>{FOOT()}</div>'

def browser(kick, h, image, url, credit):
    """A real screenshot of the product page / UI in a browser frame."""
    return f'<div class="slide"><div class="kick">{kick}</div><h2 class="sm">{h}</h2><div class="browser"><div class="bar"><i></i><i></i><i></i><u>{url}</u></div><img src="{u(image)}" style="width:100%;display:block;max-height:720px;object-fit:cover;object-position:top"></div><div class="credit in">{credit}</div>{FOOT()}</div>'

def phone(kick, h, image, credit):
    """A real mobile screenshot inside a phone frame."""
    return f'<div class="slide"><div class="kick">{kick}</div><h2 class="sm">{h}</h2><div class="phonef" style="background-image:url({u(image)})"></div><div class="credit in">{credit}</div>{FOOT()}</div>'

def compare(h, before_title, before, after_title, after):
    """Before vs after (old way vs new way). before/after = lists of short lines."""
    a = ''.join(f'<p>{x}</p>' for x in before); b = ''.join(f'<p>{x}</p>' for x in after)
    return f'<div class="slide"><h2 class="sm">{h}</h2><div class="vs"><div class="a"><h3>{before_title}</h3>{a}</div><div class="b"><h3>{after_title}</h3>{b}</div></div>{FOOT()}</div>'

def stat(kick, number, line, src=''):
    s = f'<p class="src">{src}</p>' if src else ''
    return f'<div class="slide"><div class="kick">{kick}</div><div class="stat">{number}</div><h2 class="sm">{line}</h2>{s}{FOOT()}</div>'

# ---- light "AI for builders" style (owner reference: @theopenstack, Dec 2026) ----
SERIF = os.path.join(HERE, 'fonts', 'InstrumentSerif-Italic.ttf')
def L_head(n, total):
    return f'<div class="top"><span class="kick">AI FOR BUILDERS</span><span class="badge">FREE ON GITHUB</span></div><div class="num">{n:02d}<small> /{total:02d}</small></div>'
def L_cover(line1, italic, desc, items):
    li = ''.join(f'<div><i>{i+1}</i>{t}</div>' for i, t in enumerate(items))
    return f'<div class="slide cover"><div class="top"><span class="kick">AI FOR BUILDERS</span><span class="badge">FREE ON GITHUB</span></div><h1>{line1}<em>{italic}</em></h1><p class="desc">{desc}</p><div class="list">{li}</div><div class="handle">@tilksweb</div><div class="swipe">Swipe ▸</div></div>'
def L_tool(n, total, line1, italic, chip_kind, name, note, desc, image, stars, extra, repo):
    img = f'<img src="{u(image)}">' if image else '<div class="ph">screenshot</div>'
    return f'<div class="slide">{L_head(n,total)}<h1>{line1}<em>{italic}</em></h1><div class="chip"><b>{chip_kind}</b><span>{name}</span><i>· {note}</i></div><p class="desc">{desc}</p><div class="frame">{img}<div class="stars">★ GITHUB STARS <em>{stars}</em>· {extra}</div></div><div class="repo">🔗 {repo}</div><div class="swipe">Swipe ▸</div></div>'
def L_end(line1, italic, desc):
    return f'<div class="slide cover"><h1>{line1}<em>{italic}</em></h1><p class="desc">{desc}</p><div class="handle">@tilksweb · save for later</div></div>'
def build_light(name, slides):
    global WORK
    out = os.path.join(WORK, name); os.makedirs(out, exist_ok=True)
    css = open(os.path.join(HERE, 'light.css')).read().replace('FONTDIR', 'file://' + FONTDIR).replace('SERIF', 'file://' + SERIF)
    html = os.path.join(out, 'index.html')
    open(html, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(slides)}</body></html>')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.goto('file://' + html); pg.wait_for_timeout(500)
        for i, el in enumerate(pg.query_selector_all('.slide'), 1):
            el.screenshot(path=os.path.join(out, f'{i:02d}.jpg'), type='jpeg', quality=92)
        b.close()
    print(out, len(slides)); return out
