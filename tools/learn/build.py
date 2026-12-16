"""Builds public/learn/ (index + one page per guide). Edit GUIDES, run: python3 tools/learn/build.py"""
import os, html
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','public','learn'))
NAV='''<nav><div class="wrap"><a class="logo" href="/" aria-label="tilksweb home">t<span class="i">i</span>lksweb</a>
<div class="links"><a href="/learn/" {cur}>Free guides</a><a href="/#about">About</a><a class="pill" href="/call">Book a call</a></div></div></nav>'''
FOOT='''<footer><div class="wrap"><span>© 2026 tilksweb · built in public by a chef who doesn't code</span>
<div style="display:flex;gap:22px;flex-wrap:wrap"><a href="/">Home</a><a href="/learn/">Free guides</a><a href="/privacy.html">Privacy</a></div></div></footer>'''
SITE='https://tilksweb.com'
def page(title,desc,body,cur=False,path='/learn/',ld=''):
    url=SITE+path
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}"><link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="/learn/learn.css">
<meta property="og:type" content="{'article' if ld else 'website'}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="tilksweb"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{SITE}/learn/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">{ld}</head><body>
{NAV.format(cur='aria-current="page"' if cur else '')}<main>{body}</main>{FOOT}</body></html>'''
LEVELS=[(1,'Beginner','Start here if you have never used Claude.'),(2,'Intermediate','You use Claude every week and want more from it.'),
        (3,'Advanced','Bigger projects, longer chats, real workflows.'),(4,'Builder','Build real things without being a programmer.')]
GUIDES=[]
def guide(slug,level,title,desc,mins,body): GUIDES.append(dict(slug=slug,level=level,title=title,desc=desc,mins=mins,body=body))

guide('claude-for-beginners',1,'Claude for complete beginners','What Claude is, how to start, and the first five things worth asking it.',6,'''
<p>Claude is an AI assistant made by Anthropic. You talk to it in plain words, the way you would message a smart colleague, and it answers, writes, explains, plans and checks things for you.</p>
<p>You do not need to know anything technical. If you can write a text message, you can use Claude.</p>
<h2>How to start</h2>
<ol><li>Go to <a href="https://claude.ai" rel="noopener">claude.ai</a> or download the Claude app on your phone or computer.</li>
<li>Make an account with your email.</li>
<li>Type a question in the box and press enter. That's it.</li></ol>
<h2>Five good first questions</h2>
<p>Start with something real from your own life. Real problems teach you faster than tests.</p>
<span class="prompt">Explain [something you never understood] like I'm 12.</span>
<span class="prompt">Here is an email I need to answer. Write a short, friendly reply. [paste the email]</span>
<span class="prompt">I have chicken, rice, onions and a lemon. What can I cook in 30 minutes?</span>
<span class="prompt">Make me a simple plan to learn [skill] in 4 weeks, 20 minutes a day.</span>
<span class="prompt">I want to start [idea]. Ask me 5 questions first, then tell me honestly what could go wrong.</span>
<h2>How to get better answers</h2>
<ul><li><strong>Say who it is for.</strong> "For my boss", "for a 10-year-old", "for Instagram".</li>
<li><strong>Say the format.</strong> "Three bullet points", "under 100 words", "a table".</li>
<li><strong>Keep talking.</strong> If the answer is not right, say what to change: "shorter", "less formal", "add prices". You don't have to start again.</li></ul>
<div class="tip"><p>Claude can be wrong, especially about fresh news, exact numbers and prices. For anything important, ask it where the fact comes from and check that source.</p></div>
<h2>What to do next</h2>
<p>Read <a href="/learn/prompt-rules/">5 prompt rules that fix most bad answers</a>. It takes five minutes and changes how every answer looks.</p>''')

guide('prompt-rules',1,'5 prompt rules that fix most bad answers','Simple habits that turn vague answers into useful ones. No jargon.',5,'''
<p>Most bad answers come from short, vague questions. Claude can't read your mind, so it guesses. These five habits stop the guessing.</p>
<h2>1. Give the goal, not only the task</h2>
<p>"Write a post" is a task. "Write a post that makes gym owners want to try my booking app" is a goal. The goal tells Claude what a good answer looks like.</p>
<h2>2. Add the context you'd give a person</h2>
<p>Who are you, who is it for, what happened before? Two or three sentences are enough.</p>
<span class="prompt">I run a small café in Riga. Our regulars are students. Write a sign for the counter announcing a 10% student discount on weekdays.</span>
<h2>3. Ask for the shape you want</h2>
<p>Length, format and tone. "Under 80 words, friendly, no emojis." "A table with three columns." "Steps I can follow on my phone."</p>
<h2>4. Show an example</h2>
<p>If you have a text you like, paste it and say "in this style". One good example beats a paragraph of description.</p>
<h2>5. Let it ask you first</h2>
<p>For anything bigger than a quick question, end with:</p>
<span class="prompt">Before you start, ask me the questions you need answered to do this well.</span>
<p>You answer, and the result fits your situation instead of an average one.</p>
<div class="tip"><p>Bonus: when an answer is close but not right, don't rewrite your whole question. Reply with one change at a time: "shorter", "more direct", "add a price".</p></div>''')

guide('make-your-limit-last',3,'Make your Claude limit last longer','Why you hit the usage limit so fast, and simple ways to get more out of every day.',7,'''
<p>Every Claude plan has a usage limit. When you reach it, you wait until it resets. The good news: how you work changes how fast you get there.</p>
<h2>Why long chats cost more</h2>
<p>Each time you send a message, Claude reads the whole conversation again, from the first message. A chat with 80 messages and three pasted documents is heavy, even if your new question is one line.</p>
<h2>Habits that help</h2>
<ul><li><strong>New topic, new chat.</strong> Finished the email? Start a fresh chat for the menu.</li>
<li><strong>Summarise and restart.</strong> When a chat gets long, ask: "Summarise what we decided in 10 lines." Copy that into a new chat and continue there.</li>
<li><strong>Paste only what's needed.</strong> One chapter, not the whole book. The table, not the full report.</li>
<li><strong>Ask for shorter answers.</strong> "Answer in 5 lines" saves your limit and your time.</li>
<li><strong>Batch small questions.</strong> Three questions in one message beat three separate messages in a long chat.</li></ul>
<h2>If you use Claude Code</h2>
<p>Coding sessions fill up fast because tools print a lot of text: test results, logs, file lists. An open-source plugin called <a href="https://github.com/mksglu/context-mode" rel="noopener">Context Mode</a> keeps that output outside the conversation and only gives Claude the parts it needs. Its authors report up to 99% fewer bytes in context. It is free to use; a separate paid "Gateway" service is optional.</p>
<div class="tip"><p>Before installing anything from GitHub, read its page: who made it, how many people use it, when it was last updated, and what it asks permission to do.</p></div>''')

guide('website-without-coding',4,'How I built tilksweb.com without coding','The real setup behind this site: Claude Code writes it, GitHub stores it, Cloudflare puts it online.',8,'''
<p>I'm a chef, not a programmer. This website was written by Claude Code, step by step, while I said what I wanted in plain words. Here is the whole setup, so you can copy it.</p>
<h2>The three pieces</h2>
<ol><li><strong>Claude Code</strong> writes and changes the files of the site.</li>
<li><strong>GitHub</strong> keeps every version of those files, like a save history you can always go back to.</li>
<li><strong>Cloudflare Pages</strong> takes the files from GitHub and puts them online. Every time a change is saved to GitHub, the site updates by itself.</li></ol>
<h2>How a change actually happens</h2>
<p>I describe what I want, for example:</p>
<span class="prompt">Add a page with free guides, four levels from beginner to builder. Same dark style as the homepage. Make it work well on a phone.</span>
<p>Claude Code writes the page, checks it at phone and desktop size, saves it to GitHub, and a minute later it is live. If I don't like something, I say what to change.</p>
<h2>What it costs</h2>
<ul><li>GitHub: free for this kind of project.</li>
<li>Cloudflare Pages: has a free plan that is enough for a site like this.</li>
<li>A domain name (like tilksweb.com): a small yearly fee.</li>
<li>Claude: a paid plan to use Claude Code.</li></ul>
<h2>What I learned</h2>
<ul><li><strong>Say what you want, not how to code it.</strong> "Make the button bigger on phones" works. You don't need the technical words.</li>
<li><strong>Look at the result every time.</strong> Ask for a screenshot at phone size before you approve anything.</li>
<li><strong>Small steps.</strong> One page or one change at a time is faster than one giant request.</li></ul>
<div class="tip"><p>This page you are reading was made exactly this way.</p></div>''')

import sys;sys.path.insert(0,os.path.dirname(__file__));import guides2;guides2.add(guide)
ORDER=['claude-for-beginners','set-up-claude','small-habits','prompt-rules','ask-for-more','skimmable-answers','claude-app-tour','teach-someone','free-certificate']
GUIDES.sort(key=lambda g:(g['level'],ORDER.index(g['slug']) if g['slug'] in ORDER else 99))
os.makedirs(ROOT,exist_ok=True)
# guide pages
for g in GUIDES:
    d=os.path.join(ROOT,g['slug']);os.makedirs(d,exist_ok=True)
    lv=[l for l in LEVELS if l[0]==g['level']][0]
    body=f'''<article><a class="back" href="/learn/">← All free guides</a><p class="eyebrow" style="margin-top:28px">Level {lv[0]} · {lv[1]} · {g['mins']} min read</p><h1>{g['title']}</h1><p class="lead" style="margin-bottom:34px">{g['desc']}</p>{g['body']}</article>
<section class="cta"><div class="wrap"><h2>More guides are on the way</h2><p>Free and in plain language.</p><a class="pill" href="/learn/">See all guides</a></div></section>'''
    import json
    same=[x for x in GUIDES if x['level']==g['level'] and x is not g][:2]
    i=GUIDES.index(g);nxt=GUIDES[(i+1)%len(GUIDES)]
    rel=[nxt]+[x for x in same if x is not nxt][:2]
    cards=''.join(f'<a class="card" href="/learn/{x["slug"]}/"><div class="meta"><span>Level {x["level"]}</span><span>{x["mins"]} min</span></div><h3>{x["title"]}</h3><p>{x["desc"]}</p></a>' for x in rel)
    body=body.replace('<section class="cta">',f'<section class="level"><div class="wrap"><header><span class="n">READ NEXT</span></header><div class="grid">{cards}</div></div></section><section class="cta">',1)
    path=f"/learn/{g['slug']}/"
    ld='<script type="application/ld+json">'+json.dumps([{"@context":"https://schema.org","@type":"Article","headline":g['title'],"description":g['desc'],"inLanguage":"en","datePublished":"2026-12-16","dateModified":"2026-12-16","mainEntityOfPage":SITE+path,"image":SITE+"/learn/og.jpg","author":{"@type":"Organization","name":"tilksweb","url":SITE},"publisher":{"@type":"Organization","name":"tilksweb","url":SITE}},{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":"Free guides","item":SITE+"/learn/"},{"@type":"ListItem","position":3,"name":g['title'],"item":SITE+path}]}])+'</script>'
    open(os.path.join(d,'index.html'),'w').write(page(g['title']+' · tilksweb',g['desc'],body,path=path,ld=ld))
# index
secs=''
for n,name,note in LEVELS:
    gs=[g for g in GUIDES if g['level']==n]
    cards=''.join(f'<a class="card" href="/learn/{g["slug"]}/"><div class="meta"><span>Level {n}</span><span>{g["mins"]} min</span></div><h3>{g["title"]}</h3><p>{g["desc"]}</p></a>' for g in gs)
    if not gs: cards='<div class="card soon"><div class="meta"><span>Coming soon</span></div><h3>New guides on the way</h3><p>Published here as they are finished.</p></div>'
    secs+=f'<section class="level"><div class="wrap"><header><span class="n">LEVEL {n}</span><h2>{name}</h2><span class="note">{note}</span></header><div class="grid">{cards}</div></div></section>'
body=f'''<section class="hero"><div class="wrap"><p class="eyebrow">Free guides</p><h1>Learn Claude, <em>step by step.</em></h1><p class="lead">Plain-language guides from beginner to builder. No jargon, no paywall. Written by a chef who builds his business with AI.</p></div></section>{secs}
<section class="cta"><div class="wrap"><h2>More guides are on the way</h2><p>Daily AI news and free tools on Instagram.</p><a class="pill" href="https://www.instagram.com/tilksweb/" rel="noopener">Follow @tilksweb</a></div></section>'''
open(os.path.join(ROOT,'index.html'),'w').write(page('Free Claude guides · tilksweb','Free plain-language guides to Claude, from beginner to builder.',body,cur=True))
# sitemap + robots
pub=os.path.dirname(ROOT)
urls=['/','/learn/']+[f"/learn/{g['slug']}/" for g in GUIDES]+[u for u in ['/call/','/agent/'] if os.path.isdir(os.path.join(pub,u.strip('/')))]
open(os.path.join(pub,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{u}</loc><lastmod>2026-12-16</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(os.path.join(pub,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('built',len(GUIDES),'guides,',len(urls),'urls in sitemap')
