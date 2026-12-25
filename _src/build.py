#!/usr/bin/env python3
"""Builds the Aurel website. Words and colours live in content.json next to this file (edit them at app.pagescms.org).
Run:  python3 _src/build.py .   (from the site folder)"""
import sys, pathlib, json, html
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
C = json.loads((pathlib.Path(__file__).parent / 'content.json').read_text(encoding='utf-8'))
def E(x): return html.escape(str(x), quote=False)
def STATS():
    return '\n'.join(f'  <div><b data-to="{int(x.get("number", 0))}"' + (f' data-pre="{E(x["before"])}"' if x.get('before') else '') + (f' data-suf="{E(x["after"])}"' if x.get('after') else '') + f'>{E(x.get("before",""))}{int(x.get("number",0)) if x.get("before") else 0}{E(x.get("after",""))}</b><span>{E(x.get("label",""))}</span></div>' for x in C['home'].get('stats', []))
def FAQ():
    return '\n'.join(f'    <details><summary>{E(x.get("question",""))}</summary><p>{E(x.get("answer",""))}</p></details>' for x in C.get('faq', []))
COLORS = {'white': '#FFFFFF', 'cream': '#F5F2EC', 'sand': '#E6DAC3', 'halo': '#A6BCF6', 'cobalt': '#3C5FD8', 'slate': '#6B7079'}
ACCENTS = {'halo-cream': 'linear-gradient(90deg,#A6BCF6,#F5F2EC 55%,#E6DAC3)', 'halo-cobalt': 'linear-gradient(90deg,#A6BCF6,#3C5FD8)', 'sand-cream': 'linear-gradient(90deg,#E6DAC3,#F5F2EC)'}
def STYLE_CSS():
    st = C.get('style', {})
    h = COLORS.get(st.get('headline_color', 'white'), '#FFFFFF')
    a = st.get('accent_style', 'halo-cream')
    btn = COLORS.get(st.get('button_color', 'cobalt'), '#3C5FD8')
    css = f'body.cine .cn-h1,body.cine .page-hero h1,body.cine .cn-ch h2,body.cine .sec-head h2,body.cine .cta h2{{color:{h} !important}}'
    sel = 'body.cine .page-hero h1 em,body.cine .cn-ch h2 em,body.cine .chapter h2 em,body.cine .sec-head h2 em,body.cine h2 em,.cn-h1 .cn-ln:nth-child(2) > *'
    if a in ACCENTS: css += f'{sel}{{background-image:{ACCENTS[a]} !important}}'
    else: css += f'{sel}{{background:none !important;-webkit-text-fill-color:{COLORS.get(a, "#A6BCF6")} !important;color:{COLORS.get(a, "#A6BCF6")} !important}}'
    if btn != '#3C5FD8': css += f'.signup button,.cn-hero .signup button,.nx-fb button{{background:{btn} !important}}'
    return '<style id="site-style">' + css + '</style>'

TABS = [('index.html', 'Home'), ('browser.html', 'Browser'), ('study.html', 'Study'), ('health.html', 'Health'), ('tv.html', 'Aurel TV'), ('work.html', 'Work'), ('privacy.html', 'Privacy'), ('legal.html', 'Legal')]

I = {  # 1.5px line icons, 24 grid, round ends
 'home': '<path d="M4 11l8-6 8 6v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/>',
 'search': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 'spaces': '<rect x="4" y="4" width="16" height="4" rx="1.5"/><rect x="4" y="10" width="16" height="4" rx="1.5"/><rect x="4" y="16" width="16" height="4" rx="1.5"/>',
 'cal': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 'done': '<circle cx="12" cy="12" r="8"/><path d="M8.5 12.2l2.4 2.3 4.6-4.8"/>',
 'clock': '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
 'mail': '<rect x="4" y="6" width="16" height="12" rx="2"/><path d="M4.5 7l7.5 6 7.5-6"/>',
 'bell': '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
 'tabs': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M8 6v4"/>',
 'split': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M12 5v14"/>',
 'chat': '<path d="M5 6h14a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1h-8l-4 3v-3H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z"/>',
 'note': '<path d="M6 4h9l3 3v13H6z"/><path d="M9 11h6M9 15h4"/>',
 'quote': '<path d="M7 10h3v5H6v-3a4 4 0 0 1 2-3.5M15 10h3v5h-4v-3a4 4 0 0 1 2-3.5"/>',
 'eye': '<path d="M3 12s3.5-6 9-6 9 6 9 6-3.5 6-9 6-9-6-9-6z"/><circle cx="12" cy="12" r="2.5"/>',
 'target': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6"/>',
 'grade': '<path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/>',
 'hour': '<path d="M7 4h10M7 20h10M8 4c0 5 8 5 8 8s-8 3-8 8M16 4c0 5-8 5-8 8"/>',
 'tv': '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M8 20h8"/>',
 'widget': '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="16" height="7" rx="2"/>',
 'phone': '<rect x="7" y="3" width="10" height="18" rx="2.5"/><path d="M11 18h2"/>',
 'brief': '<rect x="4" y="8" width="16" height="11" rx="2"/><path d="M9 8V6a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2M4 13h16"/>',
 'invoice': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
 'people': '<circle cx="9" cy="9" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="10" r="2.3"/><path d="M15.5 14.5a4.5 4.5 0 0 1 5 4.5"/>',
 'chart': '<path d="M4 19h16"/><path d="M6 15l4-4 3 3 5-6"/>',
 'lock': '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 'shield': '<path d="M12 3l7 3v6c0 4-3 7.5-7 9-4-1.5-7-5-7-9V6z"/>',
 'finger': '<path d="M8 11a4 4 0 0 1 8 0v2a8 8 0 0 1-1.5 4.5M12 11v3a10 10 0 0 1-2 6M5.5 9a7 7 0 0 1 13 0M7.5 18a10 10 0 0 0 .5-4v-3"/>',
 'kid': '<circle cx="12" cy="7" r="3"/><path d="M7 20v-4a5 5 0 0 1 10 0v4"/>',
 'sparkle': '<path d="M12 4v4M12 16v4M4 12h4M16 12h4M6.5 6.5l2.5 2.5M15 15l2.5 2.5M6.5 17.5L9 15M15 9l2.5-2.5"/>',
 'leaf': '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l7-7"/>',
 'down': '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19h14"/>',
 'sun': '<circle cx="12" cy="12" r="3.5"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
 'cam': '<rect x="3" y="7" width="13" height="10" rx="2"/><path d="M16 11l5-3v8l-5-3z"/>',
 'score': '<circle cx="12" cy="12" r="8"/><path d="M12 4v16M4 12h16"/>',
 'news': '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 9h8M8 13h8M8 16h5"/>',
 'moon': '<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5 7.5 7.5 0 1 0 19 14.5z"/>',
 'sync': '<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
 'watch': '<path d="M12 5a7 7 0 1 0 0 14 7 7 0 0 0 0-14z"/><path d="M12 9v3.5"/><path d="M9 2h6"/>',
 'type': '<path d="M5 7V5h14v2M12 5v14M9 19h6"/>',
 'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 'claude': '<path d="M12 4v16M4 12h16M6.3 6.3l11.4 11.4M17.7 6.3L6.3 17.7"/>',
 'book': '<path d="M5 5a2 2 0 0 1 2-2h12v16H7a2 2 0 0 0-2 2z"/><path d="M5 19V5"/>',
}

def ico(name):
    return f'<div class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg></div>'

def card(icon, title, text, tags=None, sandy=False):
    t = ''.join(f'<span>{x}</span>' for x in (tags or []))
    return f'<div class="card{" sandy" if sandy else ""} rv">{ico(icon)}<h4>{title}</h4><p>{text}</p>{f"<div class=tags>{t}</div>" if t else ""}</div>'

def rows(items):
    out = []
    for it in items:
        title, text = it[0], it[1]
        k = f'<span class="k">{it[2]}</span>' if len(it) > 2 else ''
        out.append(f'<li class="rv"><div><h4>{title}</h4>{k}</div><p>{text}</p></li>')
    return '<ul class="rows">' + ''.join(out) + '</ul>'

def signup(label='Get early access', note=True):
    n = 'Free. One email when it’s ready, no spam. <a href="legal.html#privacy-policy">Privacy</a>' if note else ''
    return f'''<form class="signup" data-form novalidate>
  <input type="email" name="email" placeholder="you@email.com" autocomplete="email" aria-label="Email address" required>
  <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn" type="submit">{label}</button>
</form><p class="signup-note">{n}</p>'''

def cta(title='Be first to try Aurel.', text='Join the waitlist. We’ll send one email when it’s ready.'):
    return f'''<section class="rule"><div class="wrap cta">
  <img class="mark" src="assets/img/aurel-mark.svg" alt="">
  <h2>{title}</h2><p class="lede">{text}</p>{signup()}
</div></section>'''

import re
TICK_A = ''.join(f'<span>{E(x)}</span>' for x in C['home']['ticker_features'])
TICK_B = ''.join(f'<span>{E(x)}</span>' for x in C['home']['ticker_lines'])
def splitify(b):
    b = b.replace('<h1>', '<h1 data-split>')
    b = re.sub(r'(<div class="sec-head"><span class="label">[^<]*</span>)<h2>', r'\1<h2 data-split>', b)
    b = re.sub(r'(<span class="label">[^<]*</span>)<h2>', r'\1<h2 data-split>', b)
    return b

import hashlib as _hl
def _v(f):
    try: return _hl.md5(open(OUT/'assets'/f,'rb').read()).hexdigest()[:8]
    except Exception: return '1'

def page(fname, title, desc, body, dark_top=False):
    cine = True
    tabs = ''.join(f'<li><a href="{f}"{" aria-current=page" if f == fname else ""}>{n}</a></li>' for f, n in TABS)
    foot_tabs = ''.join(f'<li><a href="{f}">{n}</a></li>' for f, n in TABS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#17181A">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://aurelbrowser.github.io/og.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Newsreader-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/Inter-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css?v={_v("site.css")}">
<link rel="stylesheet" href="assets/cine.css?v={_v("cine.css")}">
{STYLE_CSS()}
</head>
<body{' class="cine"' if cine else ''}>
<div class="draft l"></div><div class="draft r"></div>
<header class="nav"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Aurel home"><img src="assets/img/aurel-lockup.svg" alt="Aurel" width="123" height="28"></a>
  <nav aria-label="Main"><ul class="tabs">{tabs}</ul></nav>
  <a class="btn sm" href="index.html#join">Join the waitlist</a>
</div></header>
<div class="ticker" aria-hidden="true"><div class="trow">{TICK_A}{TICK_A}</div><div class="trow rev">{TICK_B}{TICK_B}</div></div>
<main>
{splitify(body)}
</main>
<footer><div class="wrap">
  <div><img src="assets/img/aurel-lockup.svg" alt="Aurel" width="123" height="28"><p class="tag">Your digital desk,<br><em>finally cleared.</em></p></div>
  <div><h5>Explore</h5><ul>{foot_tabs}</ul></div>
  <div><h5>Aurel</h5><ul><li><a href="index.html#join">Join the waitlist</a></li><li><a href="index.html#faq">Questions</a></li><li><a href="next.html">What’s next</a></li><li><a href="legal.html#privacy-policy">Privacy Policy</a></li><li><a href="legal.html#terms">Terms of Use</a></li></ul></div>
  <div><h5>Made for</h5><ul><li><a href="study.html">Students</a></li><li><a href="work.html">Small businesses</a></li><li><a href="tv.html">Your living room</a></li></ul></div>
  <div class="fine"><span>© 2026 Aurel</span><span>Coming soon to Mac</span></div>
</div></footer>
<dialog id="pdlg">
  <h3>Site privacy</h3>
  <p>This page collects one thing: the email address you choose to give us for the Aurel waitlist.</p>
  <h5>What we use it for</h5><p>Only to tell you when Aurel is available, and now and then about big launch news. We never sell or share it.</p>
  <h5>Your choices</h5><p>Every email has an unsubscribe link. Want your address deleted? Reply to any email and we’ll remove it.</p>
  <h5>Cookies</h5><p>No tracking cookies, no ads, no analytics. Fonts are served from this site.</p>
  <p style="margin-top:24px"><button class="btn" onclick="this.closest('dialog').close()">Got it</button></p>
</dialog>
<script src="assets/site.js?v={_v("site.js")}"></script>
{('<script src="assets/cine.js?v=' + _v('cine.js') + '"></script>') if cine else ''}
</body>
</html>
'''

# ---------------------------------------------------------------- mockups
HOME_MOCK = '''<div class="mock rv" aria-hidden="true">
  <div class="bar"><div class="lights"><i></i><i></i><i></i></div>
    <div class="omni" data-omni><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg><b></b><span class="caret"></span></div>
    <div class="space" data-space><i></i><span>School</span></div></div>
  <div class="answer" data-answer></div>
  <div class="body">
    <div class="hello"><div><div class="label" data-day>Thursday</div><h4 data-greet>Good morning, Alex.</h4></div><div class="t" data-clock>8:47</div></div>
    <div class="now"><div class="label">Right now</div><h5>Lab report, due tomorrow</h5><p>Chemistry · about 40 minutes left · free until 10:15</p>
      <div class="acts"><span>Start Focus</span><span>Work on it with Claude</span><span>Done</span></div></div>
    <div class="cols">
      <div><h6>Today</h6>
        <div class="it"><i class="cl" style="background:#3C5FD8"></i><span>Chemistry<small>9:30 · Room 214</small></span></div>
        <div class="it"><i class="cl" style="background:#6B7079"></i><span>Spare<small>10:45 · free block</small></span></div>
        <div class="it"><i class="cl" style="background:#A6BCF6"></i><span>English<small>1:10 · Room 108</small></span></div></div>
      <div><h6>Coming up</h6>
        <div class="it" data-tick><i class="c"></i><span>Read ch. 7<small>tonight</small></span></div>
        <div class="it"><i class="c"></i><span>Calc quiz<small>Friday</small></span></div>
        <div class="it"><i class="c"></i><span>Essay draft<small>Monday</small></span></div></div>
      <div><h6>Inbox</h6>
        <div class="it"><span>Ms. Rivera<small>Feedback is up</small></span></div>
        <div class="it"><span>University office<small>Your application</small></span></div>
        <div class="it"><span class="muted">7 promos hidden</span></div></div>
    </div>
  </div>
</div>'''

TV_MOCK = '''<div class="tv-wrap rv" aria-hidden="true"><div class="tv">
  <div class="sky"></div><div class="snow"></div><div class="ridge"></div><div class="lake"></div>
  <div class="ui">
    <div class="clock" data-clock>7:42</div>
    <div class="greet" data-greet>Good evening, Alex.</div>
    <div class="meta"><span>−3° · light snow</span><span class="pill"><i></i>3 new from Aurel</span><span>Leafs 2 – 1 · 2nd</span></div>
    <div class="apps">
      <div class="on"><svg viewBox="0 0 1350 1080"><use href="#m"/></svg></div><div>Calendar</div><div>Cameras</div><div>News</div><div>All apps</div>
    </div>
  </div>
</div>
<svg width="0" height="0" style="position:absolute"><defs><path id="m" fill="#A6BCF6" fill-rule="evenodd" d="M491 640L478 642L466 647L455 654L446 663L439 674L434 686L432 698L432 711L434 724L439 736L446 747L455 756L466 763L478 768L491 770L768 771L783 771L910 1040L1075 1040L625 83L617 70L608 59L596 51L582 44L568 41L554 40L539 42L525 47L512 55L502 65L493 76L490 83L40 1040L206 1040L558 291L721 639L497 639Z M860 83L852 70L842 59L830 51L817 44L803 41L788 40L774 42L760 47L747 55L736 64L727 76L721 89L718 104L717 118L719 133L724 147L1144 1040L1310 1040Z"/></defs></svg>
</div>'''

BIZ_MOCK = '''<div class="mock biz rv" aria-hidden="true">
  <div class="bar"><div class="lights"><i></i><i></i><i></i></div><div class="omni"><b>business</b></div><div class="space"><i></i><span>Business</span></div></div>
  <div class="body">
    <div class="nums"><div><span class="label">Earned · Dec</span><b data-count="2480" data-pre="$">$2,480</b></div><div><span class="label">Owed</span><b data-count="360" data-pre="$">$360</b></div><div><span class="label">Profit</span><b data-count="2190" data-pre="$">$2,190</b></div></div>
    <div class="job"><div class="d">DEC<b>14</b></div><div>Driveway clearing<small>Jordan L. · 7:30 AM · $45</small></div><span class="s">Mark done</span></div>
    <div class="job"><div class="d">DEC<b>14</b></div><div>Lesson, beginner<small>Priya S. · 4:00 PM · $60</small></div><span class="s">Mark done</span></div>
    <div class="job"><div class="d">INV<b>42</b></div><div>Invoice · Sam R.<small>$248.60 incl. HST · PDF saved</small></div><span class="s paid">Paid</span></div>
  </div>
</div>'''

WEEK_MOCK = '''<div class="mock rv" aria-hidden="true"><div class="body">
  <div class="hello"><div><div class="label">Plan my week</div><h4>Your week, <em>sorted.</em></h4></div><div class="label blue">6 blocks</div></div>
  <div class="week">
    <div class="d"><h6>MON</h6><div class="b">Chem 9:30</div><div class="b s">Study · Calc 45m</div><div class="b">English 1:10</div></div>
    <div class="d"><h6>TUE</h6><div class="b s">Lab report 1/2</div><div class="b">History 11:00</div></div>
    <div class="d"><h6>WED</h6><div class="b">Chem 9:30</div><div class="b s">Lab report 2/2</div><div class="b x">Due tomorrow</div></div>
    <div class="d"><h6>THU</h6><div class="b x">Lab report due</div><div class="b s">Study · Calc 30m</div></div>
    <div class="d"><h6>FRI</h6><div class="b x">Calc quiz</div><div class="b">Free after 2</div></div>
  </div>
</div></div>'''

FOCUS_MOCK = '''<div class="mock rv" aria-hidden="true"><div class="focus" data-focus>
  <div class="label">Focus · Chemistry</div>
  <div class="wrapr" style="margin:22px 0"><svg viewBox="0 0 200 200"><circle class="trk" cx="100" cy="100" r="90"/><circle class="prg" cx="100" cy="100" r="90"/></svg><div class="ctr"><div class="tm">17:48</div><div class="label" style="margin-top:6px">left</div></div></div>
  <p class="muted" style="font-size:14px">Social, games and video are paused. Rain sounds on.</p>
</div></div>'''

WIDGET_MOCK = '''<div class="widget rv" aria-hidden="true">
  <h5 data-greet>Good morning, Alex.</h5><div class="row2"><span>2° · light snow</span><span>2 of 5 done</span></div>
  <div class="mock" style="box-shadow:none;background:transparent;border-radius:0">
  <div class="it done"><i class="c"></i><span>Read ch. 6</span></div>
  <div class="it"><i class="c"></i><span>Lab report<small>tomorrow</small></span></div>
  <div class="it"><i class="c"></i><span>Calc quiz<small>Friday · next test</small></span></div>
  </div></div>'''

CHAT = '''<div class="mock chatm" aria-hidden="true"><div class="bar"><div class="lights"><i></i><i></i><i></i></div><div class="omni"><b>Ask Aurel</b></div><div class="space"><i></i><span>School</span></div></div><div class="body">
  <div class="q">what do I have this week?</div>
  <div class="a"><b>Tomorrow</b>Lab report, Chemistry · due 8:00 AM<b>Friday</b>Calc quiz, units 4 and 5<b>Monday</b>Essay draft, English · 1,200 words<span class="chip">Work on this with Claude</span></div>
</div></div>'''

# ---------------------------------------------------------------- pages
STATIC_HOME = HOME_MOCK.replace(' rv', '').replace('<b></b>', '<b>what’s due this week</b>').replace('data-omni', '').replace('data-answer', '').replace('data-space', '').replace('data-tick', '')

def _si(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
_SI = dict(home='<path d="M4 11l8-6 8 6v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/>', grid='<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>', sl='<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>', back='<path d="M15 5l-7 7 7 7"/>', fwd='<path d="M9 5l7 7-7 7"/>', rl='<path d="M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5"/>', srch='<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>', chk='<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>', spk='<path d="M12 4l1.8 4.7L18.5 10l-4.7 1.8L12 16.5l-1.8-4.7L5.5 10l4.7-1.3z"/>', bm='<path d="M7 4h10v16l-5-3.5L7 20z"/>', his='<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>', dl='<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/>')
_MARK = '<svg class="amk" viewBox="100 130 1811 1712"><path class="amk-r" d="M841 179L791 198L745 222L701 251L660 283L621 322L588 362L557 407L533 454L513 502L498 552L489 604L484 658L485 710L491 762L503 813L519 863L586 721L584 692L583 663L585 634L589 604L595 577L603 547L624 494L651 444L668 420L687 397L727 357L750 338L774 321ZM1237 321L1261 338L1284 357L1324 397L1343 420L1360 444L1387 494L1408 547L1416 577L1422 604L1426 634L1428 663L1427 692L1425 721L1492 863L1508 813L1520 762L1526 710L1527 658L1522 604L1513 552L1498 502L1478 454L1454 407L1423 362L1390 322L1351 283L1310 251L1266 222L1220 198L1170 179Z"/><path class="amk-a" d="M135,1817L891.5,207.4A126,126 0 0 1 1119.5,207.4L1876,1817L1598,1817L1385.1,1364L906.5,1364A110,110 0 0 1 906.5,1144L1281.7,1144L1005.5,556.4L413,1817Z"/></svg>'
SC_TOP = ('<div class="sc-top">'
  '<div class="sc-r1"><div class="sc-dots"><i></i><i></i><i></i></div>'
  f'<span class="sc-brand">{_MARK}Aurel</span><span class="sc-space"><i></i>Main</span>'
  f'<span class="sc-tab on">{_MARK}<em>Home</em></span><span class="sc-tab"><u style="background:#4285f4"></u><em>Chem lab report</em></span><span class="sc-tab"><u style="background:#2bb673"></u><em>Edsby</em></span><span class="sc-plus">+</span>'
  f'<span class="sc-ic">{_si(_SI["home"])}{_si(_SI["grid"])}{_si(_SI["sl"])}</span></div>'
  f'<div class="sc-r2"><span class="sc-ic nav">{_si(_SI["back"])}{_si(_SI["fwd"])}{_si(_SI["rl"])}</span>'
  f'<div class="sc-url">{_si(_SI["srch"])}<span>Search, or type a site</span><kbd>⌘L</kbd></div>'
  f'<span class="sc-ic">{"".join(_si(_SI[k]) for k in ["chk","spk","bm","his","dl"])}</span></div></div>')

def SCENE(cls='', health=False):
    if health:
        c1 = '<div class="sc-c sc-water" data-f="0"><span class="sc-k">Water</span><b>5<small>/8</small></b><div class="sc-drops">' + ''.join(f'<i style="--d:{k*.12}s"{" class=f" if k<5 else ""}></i>' for k in range(8)) + '</div></div>'
        c2 = '<div class="sc-c sc-sleep" data-f="1"><span class="sc-k">Sleep</span><b>7.5<small>h</small></b><div class="sc-bars">' + ''.join(f'<i style="--h:{h}%;--d:{k*.08}s"></i>' for k,h in enumerate([62,74,55,88,70,92,80])) + '</div></div>'
        now = '<div class="sc-c sc-now" data-f="4"><span class="sc-k">Lighter day</span><b>Just your top three</b><small>You logged low energy, so Home got smaller.</small></div>'
        lst = '<div class="sc-c sc-list" data-f="2"><span class="sc-k">Habits</span><div class="sc-t d"><i></i>Read 20 pages</div><div class="sc-t a"><i></i>Vitamins</div><div class="sc-t b"><i></i>Gym</div><div class="sc-t"><i></i>Stretch</div></div>'
        week = '<div class="sc-c sc-week" data-f="1"><span class="sc-k">Sleep, last 30 days</span>' + WAVE + '</div>'
        goal = '<div class="sc-c sc-goal" data-f="3"><span class="sc-k">Mood</span><b>Feeling good</b><div class="sc-moods"><i>☀︎</i><i class="on">⛅︎</i><i>☁︎</i><i>☂︎</i></div></div>'
        mail = '<div class="sc-c sc-mail" data-f="2"><span class="sc-k">Streaks</span><div class="sc-m"><i>11</i>days of reading</div><div class="sc-m"><i>4</i>days, no phone in bed</div></div>'
        hi = '<b>Good morning, Alex.</b><span>Seven hours of sleep. Nice.</span>'
    else:
        c1 = '<div class="sc-c sc-due" data-f="0"><span class="sc-k">Due this week</span><b>4</b><div class="sc-days">' + ''.join(f'<i class="{c}">{d}</i>' for d,c in [("M",""),("T","h"),("W",""),("T","h"),("F","hh"),("S",""),("S","")]) + '</div></div>'
        c2 = '<div class="sc-c sc-grade" data-f="2"><span class="sc-k">Your average</span><b>91<small>%</small></b><div class="sc-bars">' + ''.join(f'<i style="--h:{h}%;--d:{k*.08}s"></i>' for k,h in enumerate([88,94,86,97,90])) + '</div></div>'
        now = '<div class="sc-c sc-now" data-f="0"><span class="sc-k">Right now</span><b>Chemistry, Room 204</b><small>Until 1:15 PM. Then a spare.</small></div>'
        lst = '<div class="sc-c sc-list" data-f="0"><span class="sc-k">Today</span><div class="sc-t d"><i></i>Chem lab report</div><div class="sc-t a"><i></i>Essay intro draft</div><div class="sc-t b"><i></i>Calc review, unit 4</div><div class="sc-t"><i></i>Read Hamlet, act 2</div></div>'
        week = '<div class="sc-c sc-week sc-plan" data-f="1"><span class="sc-k">Plan my week</span><div class="sc-pw">' + ''.join(f'<div><small>{d}</small>' + ''.join(f'<i class="{c}" style="--d:{(k*3+j)*.1}s">{t}</i>' for j,(t,c) in enumerate(bl)) + '</div>' for k,(d,bl) in enumerate([("Mon",[("Chem","a"),("Essay","b")]),("Tue",[("Calc","c")]),("Wed",[("Essay","b"),("Chem","a")]),("Thu",[("Calc","c"),("Read","d")]),("Fri",[("Quiz","c")])])) + '</div></div>'
        goal = '<div class="sc-c sc-goal" data-f="3"><span class="sc-k">Your 2027</span><b>Get into university</b><div class="sc-pb"><i></i></div><small>Next: finish the essay</small></div>'
        mail = '<div class="sc-c sc-mail" data-f="3"><span class="sc-k">Mail that matters</span><div class="sc-m"><i>C</i>Ms. Carter · Lab due Friday</div><div class="sc-m"><i>W</i>Western · Your application</div></div>'
        hi = '<b>Good morning, Alex.</b><span>Three things due. One you can finish before lunch.</span>'
    edit = ''.join(f'<div class="sc-sw{" on" if on else ""}">{n}<i></i></div>' for n,on in [("Today",1),("Plan my week",1),("Grades",1),("Mail",1),("Habits",0)])
    return f"""<div class="sc {cls}" aria-hidden="true">
  {SC_TOP}
  <div class="sc-body"><div class="sc-hi">{hi}</div>{now}{c1}{lst}{c2}{week}{goal}{mail}</div>
  <div class="sc-edit"><b>Edit Home</b>{edit}</div>
</div>"""
WAVE = '<svg viewBox="0 0 300 90" preserveAspectRatio="none"><defs><linearGradient id="scg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cf6" stop-opacity=".5"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></linearGradient></defs><path class="f" d="M0,70 C30,40 50,60 80,45 C110,30 130,62 160,50 C190,38 210,20 240,30 C265,38 280,12 300,8 L300,90 L0,90Z"/><path class="l" d="M0,70 C30,40 50,60 80,45 C110,30 130,62 160,50 C190,38 210,20 240,30 C265,38 280,12 300,8"/></svg>'
HOMES = [('today','Today','Your classes, sorted.','What’s on right now, what’s due today and what you can knock out before lunch. Pulled from Edsby, Classroom and your own list.'),
         ('plan','Plan my week','Study time that books itself.','Aurel looks at your due dates, classes and spares, then schedules study blocks and finishes the night before.'),
         ('grades','Grades & the final','Know where you stand.','Your average in every class, and exactly what you need on the final to hit your goal.'),
         ('mail','Mail and goals','Only what matters.','Mail from teachers and schools rises to the top. Your 2027 goals sit right beside your week.'),
         ('edit','Edit Home','Only what you need.','Turn sections on or off and drag them into your order. Your Home, your way.')]
def _steps():
    return ''.join(f'<div class="cn-step" data-i="{i}"><span class="cn-num">0{i+1}</span><h3>{n}</h3><p class="cn-st">{t}</p><p>{d}</p></div>' for i,(k,n,t,d) in enumerate(HOMES))
def _mac(inner, cls=''):
    return f'<div class="cn-mac {cls}"><div class="cn-scr">{inner}</div><div class="cn-base"></div></div>'
BENTO = [('cal','Plan my week','Type “plan my week” and Aurel books study time around your classes and spares.','w2'),
         ('grade','Grades & the final','See every mark, and what you need on the exam.',''),
         ('sync','Edsby & Classroom','Every assignment and class post, pulled in for you.',''),
         ('mail','Smart Mail','Teachers, schools and universities get through. Promos don’t.',''),
         ('claude','Claude, built in','Every assignment has a “Plan it with Claude” button.',''),
         ('hour','Focus','One tap starts a study session, with rain or brown noise.',''),
         ('news','Catch me up','Back from a sick day? See what you missed and what’s next.','w2')]
def _bento():
    return ''.join(f'<div class="cn-b {c}" data-glow><div class="cn-bi">{ico(i) if i in I else ""}</div><h4>{t}</h4><p>{d}</p></div>' for i,t,d,c in BENTO)
home = f'''
<section class="cn-hero">
  <div class="cn-aura"><i></i><i></i><i></i></div><div class="cn-grain"></div>
  <div class="cn-hin">
    <span class="cn-pill"><i></i>{E(C["home"]["pill"])}</span>
    <h1 class="cn-h1"><span class="cn-ln"><span>{E(C["home"]["headline"])}</span></span><span class="cn-ln"><em>{E(C["home"]["headline_accent"])}</em></span></h1>
    <p class="cn-lede">{E(C["home"]["intro"])}</p>
    <div id="join" class="cn-join">{signup()}</div>
  </div>
  <div class="cn-scrollhint"><span></span>Scroll</div>
</section>

<section class="cn-rise" data-rise><div class="cn-sticky">
  <h2 class="cn-rise-t">Meet your new Home.</h2>
  {_mac(SCENE(), "cn-rise-mac")}
</div></section>

<section class="cn-words" data-words><p>You have a hundred and fifty tabs open in your head. Six classes. Three deadlines. A test you forgot about. That email from your teacher. Aurel closes them all into one calm page, so your head doesn’t have to hold it.</p></section>

<section class="cn-homes" data-homes><div class="cn-sticky cn-hgrid">
  <div class="cn-htext"><span class="label">One Home</span><h2>Everything you need.<br><em>Nothing you don’t.</em></h2><div class="cn-steps">{_steps()}</div><div class="cn-dots">{''.join('<i></i>' for _ in HOMES)}</div></div>
  {_mac(SCENE("sc-focus"), "cn-hmac")}
</div></section>

<section class="cn-compare"><div class="wrap">
  <div class="cn-ch"><span class="label">Light and dark</span><h2>Drag to switch.</h2><p>Study at 2 PM or 2 AM. Aurel comes in Light and Dark, and it follows your Mac.</p></div>
  <div class="cn-cmp-wrap"><img class="archie archie-sit" src="assets/img/archie-sitting.svg" alt="Archie, the Aurel mascot, sitting on the window and waving" width="118" height="130" loading="lazy"><div class="cn-cmp" data-cmp style="--x:50%"><div class="cn-cmp-l">{SCENE("sc-light")}</div><div class="cn-cmp-d">{SCENE()}</div><div class="cn-cmp-h"><span>⇆</span></div></div></div>
</div></section>

<section class="cn-stats" data-cncount><div class="wrap cn-sgrid">
{STATS()}
</div></section>

<section class="cn-bento"><div class="wrap">
  <div class="cn-ch"><span class="label">And everything else</span><h2>A browser that <em>knows your day.</em></h2></div>
  <div class="cn-bgrid">{_bento()}</div>
</div></section>

<section class="cn-gal" data-gal><div class="cn-sticky"><div class="cn-gtrack"><figure class="cn-mo" style="--g:linear-gradient(135deg,#3c5fd8,#8b5cf6)"><div class="cn-mo-art"><span>Focus</span><b>25:00</b></div><figcaption><b>Focus.</b> A timer, rain sounds and nothing else.</figcaption></figure><figure class="cn-mo" style="--g:linear-gradient(135deg,#10b981,#14b8a6)"><div class="cn-mo-art"><span>Brain dump</span><b>“essay fri at 4”</b></div><figcaption><b>Brain dump.</b> Type anything. Aurel files it as a task with a date.</figcaption></figure><figure class="cn-mo" style="--g:linear-gradient(135deg,#d97757,#f4a582)"><div class="cn-mo-art"><span>Claude</span><b>Plan it with me</b></div><figcaption><b>Claude.</b> Every task has a button that writes the prompt for you.</figcaption></figure><figure class="cn-mo" style="--g:linear-gradient(135deg,#f59e0b,#ef4444)"><div class="cn-mo-art"><span>Spaces</span><b>School · Work · Life</b></div><figcaption><b>Spaces.</b> Each with its own tabs and sign-ins.</figcaption></figure><figure class="cn-mo" style="--g:linear-gradient(135deg,#0ea5e9,#6366f1)"><div class="cn-mo-art"><span>Aurel TV</span><b>Good evening.</b></div><figcaption><b>Aurel TV.</b> Your day, on the big screen.</figcaption></figure><figure class="cn-mo" style="--g:linear-gradient(135deg,#ec4899,#a855f7)"><div class="cn-mo-art"><span>Widgets</span><b>5 / 8 glasses</b></div><figcaption><b>Widgets.</b> Tap your water right on the desktop.</figcaption></figure></div></div></section>

<section class="cn-end"><div class="cn-aura sm"><i></i><i></i></div><div class="wrap cta">
  <img class="mark cn-mark" src="assets/img/aurel-mark.svg" alt="">
  <h2>{E(C["home"]["end"]["headline"])}<br><em>{E(C["home"]["end"]["headline_accent"])}</em></h2><p class="lede">{E(C["home"]["end"]["text"])}</p>{signup()}
</div></section>

<section class="rule cn-faq" id="faq"><div class="wrap sec">
  <div class="sec-head"><img class="archie archie-faq" src="assets/img/archie-thinking.svg" alt="" width="150" height="120" loading="lazy"><span class="label">FAQ</span><h2>Questions</h2></div>
  <div class="faq">
{FAQ()}
  </div>
</div></section>
'''


browser = f'''
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["browser"]["label"])}</span>
  <h1>{E(C["pages"]["browser"]["headline"])} <em>{E(C["pages"]["browser"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["browser"]["intro"])}</p>
  <div class="subnav mt"><a href="#home">Home</a><a href="#ask">Ask Aurel</a><a href="#address">Address bar</a><a href="#spaces">Spaces</a><a href="#tabs">Tabs</a><a href="#tidy">Little things</a><a href="#look">The look</a><a href="#everywhere">Everywhere</a></div>
</div></section>

<section class="rule"><div class="wrap scrub-sec"><p class="scrub" data-scrub>47 tabs is a lot. <em>Here’s one.</em> Aurel opens every site you already use, and quietly handles everything around them so you don’t have to.</p></div></section>
<div class="wrap">
<section class="chapter" id="home"><aside><div class="num">i.</div><span class="label">Home</span><h2>Your Home</h2><p>Everything in your head, on one calm page. Only what you turn on.</p></aside>
<div>
  <div class="rv">{_mac(SCENE())}</div>
  <div class="mt-l">{rows([
    ('Seven layouts', 'Flow, Bento, Notebook, Calm, Day line, Orbit and The Daily. Pick one in the welcome quiz and switch any time in Edit Home.', 'Edit Home'),
    ('Only what you need', 'Edit Home turns sections on or off (Today, At a glance, This week, Mail, Your 2027, Top 3, One line a day, Streaks, Photos) and drags them into your order.'),
    ('At a glance', 'Water, sleep, mood, energy and habits, one tap to log. Tap a tile for the big number and your last 30 days.'),
    ('Right now', 'Home always knows what’s on: your class, a free block, or that your evening is yours, with Start Focus and Plan it with Claude one tap away.'),
    ('It knows your timetable', 'Connect Edsby and Aurel quietly pulls your timetable, class posts and due dates, so Home always knows your next class, and when it’s a spare or lunch.', 'Edsby'),
    ('Smart Mail', 'Gmail, Calendar and Classroom flow into Home. Only teachers, schools, universities and real people get through. Newsletters and promos stay out of your way. Add more than one account, like school and personal.', 'Gmail · Calendar · Classroom'),
    ('Weather that warns you', 'The forecast for your city, with a heads-up for snow, rain and storms. Only the city is used, never your exact location.'),
    ('The Full dashboard', 'Want every number at once? One click opens the full dashboard: a big greeting, your urgent count, due today, new mail, and calm widgets in neat columns.'),
    ('A Calendar page', 'Every calendar you have, iCloud, every Gmail and school, in one place: your week at a glance and the next three weeks day by day. Show or hide any calendar with one click.', 'type “calendar”'),
    ('Meetings, one tap away', 'When a meeting with a Meet or Zoom link is about to start, Home shows a one-tap Join, with a note already open for your notes. Screen sharing works right inside Aurel.'),
    ('Events from your email', 'Emails that mention a meeting, call, game or event with a date show up as “From your email”. Click Add and it’s on your calendar.'),
  ])}</div>
</div></section>

<section class="chapter" id="ask"><aside><div class="num">ii.</div><span class="label">Ask Aurel</span><h2>Just ask.</h2><p>A little chat that knows your schoolwork.</p></aside>
<div>
  <div class="grid g2">
    {card('chat', '“What do I have this week?”', 'Get a full day-by-day breakdown from Edsby, Classroom, your to-dos, your calendar and your exams. Ask about tomorrow, the weekend, one class, tests, your busiest day or what’s overdue.', ['⌘⇧K'])}
    {card('sync', '“I missed a week”', 'Back from a trip or a sick day? Aurel shows what came due while you were away, flags missed tests so you can book make-ups, lists every class post, and lays out the next two weeks.', ['Catch me up'])}
    {card('claude', 'Work on it with Claude', 'Every assignment, test and to-do has a Claude button that opens the Claude sidebar with a plan-it-with-me prompt. Open the sidebar any time with <span class=kbd>⌘J</span>.', ['Claude sidebar'])}
    {card('done', 'Act on the answer', 'Plan anything that isn’t on your list yet, or tick off to-dos right from the answer. Or just type your question into the address bar.', ['Plan · Tick off'])}
  </div>
</div></section>

<section class="chapter" id="address"><aside><div class="num">iii.</div><span class="label">Address bar &amp; ⌘K</span><h2>Type more than websites.</h2><p>The one line where everything starts.</p></aside>
<div>{rows([
  ('Answers as you type', 'Do math, convert units and start timers. Ask what’s due or when your next class is. Type “docs” or “gmail” and it opens the right account.', '(4^3 + 6) / 2  →  35'),
  ('Capture without leaving', 'Type “todo lab report fri” or “note ask about the test”. It’s saved with the page you were on.', 'todo · note'),
  ('Press ⌘K for anything', 'The command bar finds every feature, setting and tab, and even searches the words inside your open tabs.', '⌘K'),
  ('It remembers what you read', 'Type a few words you remember and Aurel finds the page, even after you closed it. And it switches to a tab you already have instead of opening it twice.', 'Page memory'),
  ('Snippets', 'Save text you type a lot, then type its shortcut, like ;ty, in any box on any website and it expands.', ';ty  →  Thank you so much!'),
])}</div></section>

<section class="chapter" id="spaces"><aside><div class="num">iv.</div><span class="label">Spaces</span><h2>Three Spaces. <em>Zero noise.</em></h2><p>School, Business and Main, completely separate.</p></aside>
<div>{rows([
  ('Separate everything', 'Each Space has its own tabs, its own pinned tabs and its own sign-ins, so you can be logged into two Google accounts at once.'),
  ('Work mode', 'Flip any Space to Work and its Home shows meetings instead of classes.'),
  ('Sort Tabs', 'One command sends stray tabs to the right Space. Aurel learns where your sites belong.', '⌘K → Sort Tabs'),
  ('Auto-Spaces', 'School switches on by itself for the school day, and steps aside when it’s over.'),
])}</div></section>

<section class="chapter" id="tabs"><aside><div class="num">v.</div><span class="label">Tabs</span><h2>Tabs that look after themselves.</h2><p>47 tabs is a lot. Here’s one.</p></aside>
<div class="grid g2">
  {card('tabs', 'Pinned tabs', 'Right-click a tab to pin the sites you always need. They stay put in every session.')}
  {card('split', 'Split View', 'Put two pages side by side, like your notes next to the reading.')}
  {card('moon', 'Tabs that sleep', 'Tabs you ignore fall asleep after an hour and rest on the Tab Shelf after eight. Nothing is lost.')}
  {card('eye', 'Video that follows you', 'A playing video pops out on its own when you switch tabs.')}
  {card('spaces', 'Tab Sets', 'Save a whole project as a Tab Set and reopen it in one click.', ['⌘K → Save Tabs as a Set'])}
  {card('watch', 'Page Watch', 'Waiting on new marks, an application update or a price drop? Right-click any page and Aurel quietly re-checks it, then taps you the moment it changes.')}
</div></section>

<section class="chapter" id="tidy"><aside><div class="num">vi.</div><span class="label">Little things</span><h2>Aurel tidies up for you.</h2><p>The small stuff, handled.</p></aside>
<div>{rows([
  ('Downloads that sort themselves', 'Files land in Documents, Images, Video and Installers, and anything from Edsby or Classroom goes into a School folder.'),
  ('Your rules, per site', 'Right-click any website for Dark Mode or to block autoplaying videos. Aurel remembers your zoom on every site.'),
  ('Screenshot &amp; annotate', 'Capture the whole page, draw arrows, and send. Copy a clean link without the tracking junk.'),
  ('Send it to your phone', 'Share any page to your phone with a QR code.'),
  ('Countdowns', 'Add big dates in Customize and watch the countdown on Home.'),
  ('Your default browser', 'Make Aurel your default and every link opens in it. Google sign-in happens right inside Aurel, no other browser needed.'),
])}</div></section>

<section class="chapter" id="look"><aside><div class="num">vii.</div><span class="label">The look</span><h2>Made to feel good.</h2><p>Quiet by default. A little festive when it counts.</p></aside>
<div class="grid g2">
  {card('sun', 'Three looks', 'Aurel Dark, Light and Colour. Quiet type, room to breathe and one blue dot, with colour only where it matters.')}
  {card('leaf', 'A little festive', 'On the holidays you celebrate, like Hanukkah, Diwali, Christmas and Lunar New Year, the logo, the Dock icon and the tab colour change. Nothing else gets in your way.')}
  {card('sparkle', 'Little extras', 'A daily thought, calendar birthdays, and rain, ocean or brown-noise sounds while you focus.')}
  {card('chart', 'Year in Aurel', 'At the end of the year, get your own recap: your focus time, your streaks and how your year went.')}
</div></section>

<section class="chapter" id="everywhere"><aside><div class="num">viii.</div><span class="label">Everywhere</span><h2>Tick it off <em>once.</em></h2><p>Your Mac, your desktop, your phone and your TV stay in step.</p></aside>
<div>
  <div class="split" style="gap:40px">
    <div>{WIDGET_MOCK}</div>
    <ul class="checks">
      <li><b>Aurel Widget.</b> A compact Aurel Home on your desktop: the weather, what’s on today, your next to-dos, what’s late, your next test and what you’re focused on.</li>
      <li><b>Apple Reminders, mirrored.</b> Your to-do list and an “Aurel” list in Reminders stay an exact match. Add, tick, rename or move a date on your Mac or iPhone and it changes everywhere within seconds.</li>
      <li><b>Apple Calendar.</b> Tests, exams and big assignments go on an “Aurel” calendar on your Mac, your phone and your TV, then drop off when you finish them.</li>
      <li><b>A file Claude can read.</b> Aurel can keep an up-to-date “My Schoolwork” document with the next five weeks, so Claude always knows what you have coming up.</li>
      <li><b>Aurel TV.</b> Your to-dos and the next two weeks show up on the big screen. <a href="tv.html">See Aurel TV</a>.</li>
    </ul>
  </div>
</div></section>
</div>

<section class="rule"><div class="wrap sec">
  <div class="note-strip"><span>Updated every week</span><span>Learn Aurel tour built in</span><span>Runs on the Chrome engine</span><span>Made for Mac</span></div>
</div></section>
{cta()}
'''

study = f'''
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["study"]["label"])}</span>
  <h1>{E(C["pages"]["study"]["headline"])} <em>{E(C["pages"]["study"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["study"]["intro"])}</p>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="split">
    <div><span class="label">Plan My Week</span><h2>Study time that <em>books itself.</em></h2>
      <p class="lede">Aurel looks at your due dates, classes, spares and calendar, then schedules study blocks for you, splitting big things into sessions and finishing the night before.</p>
      <ul class="checks"><li>Type “plan my week” or press <span class="kbd">⌘K</span></li><li>Every evening, Home shows tonight’s plan</li><li>On Sundays, a private weekly recap</li><li>Exam mode adds extra sessions, countdowns and an evening nudge</li></ul></div>
    {WEEK_MOCK}
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="sec-head"><span class="label">Never miss an assignment</span><h2>It reads the fine print <em>for you.</em></h2></div>
  <div class="grid g3">
    {card('search', 'Every course, every day', 'Once a day Aurel opens every Edsby course, reads the whole class feed and My Work, and adds anything you don’t have straight to your to-dos. Classroom too.', ['Edsby', 'Classroom'])}
    {card('note', 'Hidden in posts and docs', 'Assignments buried in a class post or a Google Doc still get caught, with the right due date.')}
    {card('cal', 'Plan this assignment', 'On any school site, Aurel reads the instructions, finds the due date and the steps, and spreads them out so you finish a day early. Big projects get each part as its own milestone.', ['⌘⇧P'])}
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="split rev">
    <div><span class="label">Focus mode</span><h2>Sit down. <em>Start.</em></h2>
      <p class="lede">Pick how long, 15 to 90 minutes or your own, and what you’re working on. Aurel blocks social media, games and video sites until it ends.</p>
      <ul class="checks"><li>Hit your daily goal to build a streak on Home</li><li>Rain, ocean or brown-noise sounds</li><li>Open those sites during class and Aurel gently reminds you where you are</li><li>Your TV switches to a full-screen Focus room</li></ul></div>
    <div class="archie-top"><img class="archie" src="assets/img/archie-focused.svg" alt="Archie with his headphones on, focused" width="112" height="116" loading="lazy">{FOCUS_MOCK}</div>
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="sec-head"><span class="label">Marks &amp; time</span><h2>Know where you stand.</h2></div>
  <div class="grid g3">
    {card('grade', 'Grades, added up', 'Marks from Google Classroom and Edsby become live course averages, with an alert when a new mark is posted. Add any other course yourself.', ['type “grades”'])}
    {card('target', 'The final you need', 'Set what the final is worth and your goal, and Aurel tells you exactly what you need.', ['“what do I need”'])}
    {card('hour', 'Screen Time, built in', 'See how long you spend on each site and set daily limits. Hit your limit and Aurel steps in with a calm “Time’s up”, with an option for five more minutes.', ['Counted on your Mac'])}
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="sec-head"><span class="label">Research kit</span><h2>From first source to <em>Works Cited.</em></h2></div>
  {rows([
    ('Highlights that stay', 'Highlight any page and it’s still there next time. Right-click to save a highlight to Notes, with its source.'),
    ('Cite this page', 'Right-click any page for a ready-to-paste MLA or APA citation.', 'MLA · APA'),
    ('Citation Library', 'Save sources into projects and copy a finished Works Cited or References list.'),
    ('Reader Mode &amp; Reading List', 'Strip away ads and clutter. Save articles and Aurel reopens each one right where you stopped.'),
    ('Notes that keep their place', 'Every note remembers the page you were on. Copy them all with sources for your bibliography.'),
    ('Email a teacher', 'Polite, ready-made templates for asking for an extension, help or feedback.'),
  ])}
</div></section>
{cta()}
'''

TV_STORY = '''<div class="tv-wrap" aria-hidden="true"><div class="tv">
  <div class="sky"></div><div class="snow"></div><div class="ridge"></div><div class="lake"></div>
  <div class="scr" data-tvs="0"><div class="clock" data-clock>7:42</div><div class="greet" data-greet>Good evening.</div><div class="meta"><span>−3° · light snow</span><span class="pill"><i></i>3 new from Aurel</span></div><div class="apps"><div class="on">Aurel</div><div>Calendar</div><div>Cameras</div><div>News</div></div></div>
  <div class="scr" data-tvs="1" style="background:rgba(17,18,20,.82)"><h4>To-dos</h4><div class="li done"><i></i>Read ch. 6</div><div class="li sel"><i></i>Lab report · tomorrow</div><div class="li"><i></i>Calc quiz · Friday</div><div class="li"><i></i>Essay draft · Monday</div><div class="li"><i></i>Email Ms. Rivera</div></div>
  <div class="scr" data-tvs="2" style="background:rgba(17,18,20,.82)"><h4>Right now</h4><div class="nowg"><div><span>In Aurel · 42 min</span><b>Lab report draft</b><span>Chemistry · Google Docs</span><div class="bar2"><i></i></div><span style="display:block;margin-top:.6em">Today · 3 of 5 done</span></div><div><span>Claude</span><b>Outline my conclusion</b><span>Next · Calc quiz review</span></div></div></div>
  <div class="scr" data-tvs="3" style="background:rgba(17,18,20,.9)"><h4 style="text-align:center">Focus · Chemistry</h4><div class="ring" data-tvring><svg viewBox="0 0 100 100"><circle class="trk" cx="50" cy="50" r="46"/><circle class="prg" cx="50" cy="50" r="46"/></svg><b>21:00</b></div></div>
</div></div>'''
tv = f'''
<section class="dark"><div class="wrap page-hero">
  <span class="label blue">{E(C["pages"]["tv"]["label"])}</span>
  <h1>{E(C["pages"]["tv"]["headline"])} <em>{E(C["pages"]["tv"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["tv"]["intro"])}</p>
  <div class="mt-l tilt-wrap"><div data-tilt>{TV_MOCK}</div></div>
</div></section>

<section class="dark"><div class="wrap sec rule">
  <div class="sec-head"><span class="label">The home screen</span><h2>A living sky <em>outside your window.</em></h2></div>
  <div class="grid g3">
    {card('sun', 'Follows the real weather', 'The scene changes with the weather and the seasons on its own: snow, a frozen lake, spring green. Evergreens stay green.')}
    {card('clock', 'The time, big and quiet', 'A large clock, a greeting for the time of day, the weather, and the top news of the day.')}
    {card('tv', 'Only your apps', 'No ads and no recommendation rows. Just the apps you use, in the order you want.')}
    {card('moon', 'Ambient mode', 'When nothing’s playing, the TV turns into a calm picture of the sky instead of a screensaver full of ads.')}
    {card('sparkle', 'Holiday modes', 'Christmas from late November to New Year’s, and a Hanukkah menorah with the right number of candles each night.')}
    {card('news', 'Morning &amp; evening briefings', 'Start the day with what’s ahead and end it with what got done, read out on the big screen.')}
  </div>
</div></section>


<section class="dark"><div class="wrap sec rule" style="padding-bottom:0">
  <div class="sec-head"><span class="label">Aurel, on the big screen</span><h2>Your day, <em>from across the room.</em></h2><p class="lede">Aurel TV is linked to Aurel on your Mac over your home network. Scroll to see what it shows.</p></div>
  <div class="story">
    <div class="steps">
      <div class="step"><span class="label">Home</span><h3>A living sky <em>and your apps.</em></h3><p>The time, a greeting, the weather and a “3 new from Aurel” pill. The scene outside follows the real weather and seasons.</p></div>
      <div class="step"><span class="label">To-dos</span><h3>Tick it off <em>with the remote.</em></h3><p>A full-screen checklist of your to-dos and the next two weeks. Tick something off and it’s done in Aurel and Apple Reminders too.</p></div>
      <div class="step"><span class="label">NOW</span><h3>What you’re <em>working on.</em></h3><p>The page you have open in Aurel, how long you’ve been on it, your Claude chat, today’s progress and what’s next.</p></div>
      <div class="step"><span class="label">Focus room</span><h3>A countdown <em>you can see from the couch.</em></h3><p>Start Focus on your Mac and the TV switches to a big ring, then goes back when you’re done.</p></div>
    </div>
    <div class="stage"><div class="meter"><i></i></div>
      <div class="scene on" data-scene="0" style="opacity:1;transform:none">{TV_STORY}</div>
    </div>
  </div>
</div></section>


<section class="dark"><div class="wrap sec rule">
  <div class="sec-head"><span class="label">When it matters</span><h2>Taps you on the shoulder. <em>Only then.</em></h2></div>
  <div class="grid g3">
    {card('score', 'Game-day scores', 'Your teams’ scores pop up quietly during the game, so you never have to switch away from what you’re watching.')}
    {card('cam', 'Who’s at the door', 'Connect your cameras and a small live view appears when someone walks up, only while the TV is on.')}
    {card('sync', 'Always in sync', 'Tick something off on the TV and it’s done in Aurel and Apple Reminders too.')}
  </div>
</div></section>
<section class="dark">{cta('Want Aurel TV?', 'Join the waitlist. Aurel for Mac comes first, and waitlist members hear about Aurel TV first too.').replace('class="rule"', '')}</section>
'''

work = f'''
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["work"]["label"])}</span>
  <h1>{E(C["pages"]["work"]["headline"])} <em>{E(C["pages"]["work"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["work"]["intro"])}</p>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="split">
    {BIZ_MOCK}
    <div><span class="label">Business Hub</span><h2>Clients, jobs and <em>money, sorted.</em></h2>
      <ul class="checks">
        <li><b>Clients in one place.</b> Call, text, email or get directions in one tap. Notes like gate codes stay with each client.</li>
        <li><b>Invoices in seconds.</b> Mark a job done and Aurel makes a numbered invoice with tax, saved as a clean PDF and ready to send.</li>
        <li><b>Know your numbers.</b> What you earned, what’s owed, expenses and profit, with a spreadsheet export for tax time.</li>
        <li><b>Today on Home.</b> Home shows today’s jobs and any overdue invoices.</li>
      </ul></div>
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="sec-head"><span class="label">Stay in touch</span><h2>One message. <em>Every client.</em></h2></div>
  <div class="grid g3">
    {card('people', 'Message everyone at once', 'One message, personalised with each name, sent from your own Messages or Mail.')}
    {card('bell', 'Snow-day alerts', 'Snow in the forecast? Aurel reminds you to tell your snow clients before the first flake.')}
    {card('brief', 'Ready for every meeting', 'Before a meeting, see who’s coming, the agenda and your last note. Join in one click, with a note already open.')}
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="sec-head"><span class="label">For your workday</span><h2>Work stays <em>in Work.</em></h2></div>
  {rows([
    ('A Work Space', 'Flip any Space to Work and its Home shows meetings instead of classes, with its own tabs and sign-ins.'),
    ('Page Watch for prices', 'Watch a supplier’s page or a listing and get a notification when the price drops.'),
    ('Snippets', 'Your address, your rates, your sign-off. Type a short shortcut and it expands anywhere.'),
    ('Screen sharing', 'Present right from Aurel in Google Meet or Zoom.'),
    ('Everything stays on your Mac', 'Your clients, jobs and invoices never leave your computer. Invoices are PDFs you send yourself.'),
  ])}
</div></section>
{cta()}
'''

privacy = f'''
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["privacy"]["label"])}</span>
  <h1>{E(C["pages"]["privacy"]["headline"])} <em>{E(C["pages"]["privacy"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["privacy"]["intro"])}</p>
  <div class="pv-legal"><span>Looking for the fine print?</span><a href="legal.html#privacy-policy">Privacy Policy</a><a href="legal.html#terms">Terms of Use</a></div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="grid g3">
    {card('eye', 'Read-only access', 'Aurel can read your mail and calendar to brief you. It can never send, delete or change anything.')}
    {card('shield', 'Trackers and bad sites, blocked', 'Ads, trackers and known phishing pages are stopped before they load.')}
    {card('chart', 'See what was blocked', 'A privacy report shows every tracker Aurel stopped, today, this week and all time.')}
    {card('finger', 'Lock with Touch ID', 'Keep your Home private when someone else is at your Mac.')}
    {card('kid', 'Parent &amp; teacher lock', 'A PIN protects screen-time limits and Focus, so they actually stick.')}
    {card('sun', 'Only your city', 'Weather uses the city you type, never your exact location. Screen Time is counted on your Mac only.')}
  </div>
</div></section>

<section class="rule"><div class="wrap sec">
  <div class="split">
    <div><span class="label">In plain words</span><h2>What Aurel knows, <em>and where it lives.</em></h2></div>
    {rows([
      ('Your accounts', 'Google, Edsby and Apple sign-ins are stored in your Mac’s own keychain and app folder.'),
      ('Your to-dos and notes', 'Saved on your Mac. If you turn on Apple Reminders and Calendar, they sync through your own iCloud.'),
      ('Aurel TV', 'Talks to your Mac directly over your home network. Nothing goes through us.'),
      ('Claude', 'Nothing is shared with Claude until you open the sidebar or press a Claude button yourself.'),
      ('This website', 'Collects only the email you give us for the waitlist. No tracking cookies, no ads.'),
    ])}
  </div>
</div></section>
{cta()}
'''

H_STEPS = [('water','Water','One tap a glass.','Tap the drops on Home or right on your desktop widget. Aurel keeps count, and nudges you if you fall behind.'),
           ('sleep','Sleep','See your nights.','Log last night in a tap. Tap the number to see your last 30 nights and your usual.'),
           ('habits','Habits & streaks','Small things, every day.','Read 20 pages. Vitamins. No phone in bed. Tick them off and watch the streak grow.'),
           ('mood','Mood & energy','How are you, really?','Four taps for how you feel and a slider for your energy. Spot the pattern over a month.'),
           ('light','Lighter days','Rough day? Aurel gets it.','Log low energy or a rough mood and Home shrinks to just your top three things.')]
health = f'''
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["health"]["label"])}</span>
  <h1>{E(C["pages"]["health"]["headline"])} <em>{E(C["pages"]["health"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["health"]["intro"])}</p>
</div></section>
<section class="cn-homes" data-homes><div class="cn-sticky cn-hgrid">
  <div class="cn-htext"><span class="label">Built in</span><h2>Feel better,<br><em>study better.</em></h2><div class="cn-steps">{''.join(f'<div class="cn-step" data-i="{i}"><span class="cn-num">0{i+1}</span><h3>{n}</h3><p class="cn-st">{t}</p><p>{d}</p></div>' for i,(k,n,t,d) in enumerate(H_STEPS))}</div><div class="cn-dots">{''.join('<i></i>' for _ in H_STEPS)}</div></div>
  {_mac(SCENE("sc-focus", health=True), "cn-hmac")}
</div></section>
<section class="rule"><div class="wrap sec">
  <div class="sec-head"><span class="label">The little things</span><h2>Private, gentle, <em>and yours.</em></h2></div>
  <div class="grid g3">
    {card('leaf', 'Never preachy', 'No calorie counts, no shame. Just simple check-ins you can turn off any time in Edit Home.')}
    {card('chart', '30-day trends', 'Tap any number to see the big picture: your last 30 days and whether you’re up or down from your usual.')}
    {card('lock', 'Stays on your Mac', 'Your health check-ins never leave your computer. No account, no cloud, no ads.')}
    {card('widget', 'On your desktop', 'Log water or tick a habit right from the Aurel widget, without opening the browser.')}
    {card('note', 'One line a day', 'Write one sentence about your day. Look back at the whole year in December.')}
    {card('target', 'Linked to your goals', 'Habits can belong to a 2027 goal, so the small things add up to the big ones.')}
  </div>
</div></section>
{cta('Look after future you.', 'Join the waitlist. We’ll send one email when Aurel is ready.')}
'''

LEGAL_EMAIL = f'<a href="mailto:{E(C["contact_email"])}">{E(C["contact_email"])}</a>'
LEGAL_TOC = [('privacy-policy','Privacy Policy'),('terms','Terms of Use'),('trademarks','Trademarks')]
legal = f'''
<style>/* legal */
.lg{{max-width:820px !important;padding-top:40px;padding-bottom:80px}}
.lg-doc{{padding:40px 0 30px;border-bottom:1px solid rgba(255,255,255,.07);scroll-margin-top:90px}}
.lg-doc h2{{font:600 40px/1.05 var(--sans) !important;letter-spacing:-.04em;color:#A6BCF6 !important;margin:0 0 8px}}
.lg-doc h3{{font:600 19px/1.3 var(--sans);letter-spacing:-.015em;color:#fff;margin:34px 0 8px}}
.lg-doc p,.lg-doc li{{color:rgba(238,240,246,.72);font-size:16.5px;line-height:1.7}}
.lg-doc b{{color:#fff;font-weight:600}}
.lg-doc ul{{padding-left:20px}}
.lg-meta{{font-size:14px !important;color:rgba(238,240,246,.45) !important}}
.lg-short{{margin:22px 0 10px;padding:22px 24px;border-radius:20px;background:rgba(166,188,246,.07);border:1px solid rgba(166,188,246,.2);color:rgba(238,240,246,.85);font-size:16.5px;line-height:1.65}}
.lg-table{{overflow-x:auto;border-radius:16px;border:1px solid rgba(255,255,255,.08);margin:14px 0}}
.lg-table table{{width:100%;border-collapse:collapse;font-size:14.5px}}
.lg-table th,.lg-table td{{text-align:left;vertical-align:top;padding:12px 14px;border-bottom:1px solid rgba(255,255,255,.06);color:rgba(238,240,246,.72)}}
.lg-table th{{color:#fff;font-weight:600;background:rgba(255,255,255,.04)}}
.lg-table tr:last-child td{{border-bottom:0}}</style>
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["legal"]["label"])}</span>
  <h1>{E(C["pages"]["legal"]["headline"])} <em>{E(C["pages"]["legal"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["legal"]["intro"])}</p>
  <div class="subnav mt">{''.join(f'<a href="#{k}">{n}</a>' for k,n in LEGAL_TOC)}</div>
</div></section>
<section class="rule"><div class="wrap lg">
<article class="lg-doc" id="privacy-policy">
<h2>Privacy Policy</h2>
<p class="lg-meta">Effective December 22, 2026 · Covers the Aurel app for Mac, Aurel TV, the Aurel desktop widget and aurelbrowser.github.io</p>
<div class="lg-short"><b>The short version.</b> Aurel runs on your Mac. We don’t run servers for the app, there’s no Aurel account, and we never receive your browsing, mail, schoolwork, grades, habits or anything else you do in Aurel. There are no ads, no analytics and no tracking code. The only thing we ever collect is the email you choose to give us for the waitlist.</div>
<h3>1. Who we are</h3>
<p>“Aurel”, “we” and “us” mean the team that makes the Aurel browser and this website. “You” means the person using them.</p>
<h3>2. What we collect</h3>
<p><b>The waitlist.</b> If you join the waitlist on this website, you give us your email address. It’s stored in a Google Form that only the Aurel team can see. We use it to tell you when Aurel is ready and, now and then, about big launch news. Every email has an unsubscribe link, and you can ask us to delete your address at any time.</p>
<p><b>Nothing else.</b> The Aurel app has no sign-up, no Aurel account, no usage analytics and no crash reports sent to us. We don’t sell, rent or share personal information.</p>
<h3>3. What stays on your Mac</h3>
<p>To work, Aurel keeps this only on your own computer, in your Mac user folder:</p>
<ul>
<li>Browsing data: history, bookmarks, cookies, downloads and site permissions.</li>
<li>Passwords and sign-ins that websites save, protected by macOS Keychain.</li>
<li>Your Home: to-dos, notes, goals, your week plan, Spaces, layout and settings.</li>
<li>Health check-ins, if you use them: water, sleep, habits, mood, energy, streaks and your one line a day.</li>
<li>School information you connect: Edsby posts, due dates, timetables, Google Classroom work and grades you enter.</li>
<li>Google sign-in tokens, if you connect a Google account, encrypted with macOS Keychain.</li>
</ul>
<p>This information only leaves your Mac when it goes to the service it belongs to. For example, your Google sign-in goes only to Google.</p>
<h3>4. Services Aurel talks to</h3>
<p>Like any browser, Aurel loads the websites you visit, and those sites have their own privacy policies. Aurel itself only contacts these services, and only for the reason listed:</p>
<div class="lg-table"><table>
<tr><th>Service</th><th>When</th><th>What is sent</th></tr>
<tr><td>Google (Gmail, Calendar, Classroom)</td><td>Only if you connect a Google account</td><td>Your access token, to read the mail, events and assignments shown on Home. Aurel can’t send email or change your account.</td></tr>
<tr><td>Your school’s Edsby site</td><td>Only if you add your Edsby address</td><td>Your Edsby session, to read your classes, posts and due dates</td></tr>
<tr><td>Apple Reminders and Calendar</td><td>Only if you turn on syncing</td><td>Your to-dos and big dates, handled by macOS on your Mac</td></tr>
<tr><td>Open-Meteo (weather)</td><td>Only if you pick a weather city</td><td>The city you choose and its rough location. Never your device’s location.</td></tr>
<tr><td>Claude (claude.ai)</td><td>Only if you open the Claude sidebar</td><td>Whatever you type or add there, under Anthropic’s own terms and privacy policy</td></tr>
<tr><td>Safety and ad-block lists</td><td>About once a day</td><td>A request to download public lists of dangerous sites, ads and trackers. Your browsing is checked on your Mac.</td></tr>
<tr><td>Your search engine</td><td>When you search</td><td>What you type in the address bar</td></tr>
<tr><td>Aurel TV</td><td>Only if you use Aurel TV</td><td>Your to-dos, calendar and Focus sessions, sent over your home network to your own TV</td></tr>
</table></div>
<p>Each service may see your IP address, like any internet connection.</p>
<h3>5. Google user data</h3>
<p>Aurel’s use of information received from Google APIs follows the Google API Services User Data Policy, including the Limited Use requirements. Google data is only used to show you your own mail, events and assignments. It isn’t transferred to anyone, used for ads, used to train AI or read by any person. You can disconnect any time in Aurel’s settings or at myaccount.google.com/permissions.</p>
<h3>6. This website</h3>
<p>This site is hosted on GitHub Pages, which may log your IP address for security, under GitHub’s privacy statement. The site uses no cookies, no analytics and no ads, and its fonts are served from the site itself. If you join the waitlist, Google receives the form under Google’s privacy policy.</p>
<h3>7. Your choices</h3>
<ul>
<li>Disconnect Google, Edsby or Apple syncing in Aurel’s settings at any time.</li>
<li>Turn health check-ins off in Edit Home, and clear history or site data from Aurel’s History panel.</li>
<li>To erase everything, quit Aurel, delete the Aurel folder in ~/Library/Application Support, then delete the app.</li>
<li>To leave the waitlist, use the unsubscribe link in any email, or contact us and we’ll delete your address.</li>
</ul>
<p>Because we hold no app data about you, every copy of it is on your Mac and under your control.</p>
<h3>8. Security</h3>
<p>Aurel uses macOS Keychain for passwords and tokens, blocks known phishing and malware sites, and blocks ads and trackers by default. No software is perfectly secure, so keep your Mac’s password, FileVault and updates turned on.</p>
<h3>9. Students and children</h3>
<p>Aurel is made for students, and isn’t meant for children under 13. If you’re under the age of majority where you live, use Aurel with a parent or guardian’s involvement. School and Google accounts you connect also follow your school’s and Google’s rules.</p>
<h3>10. Changes</h3>
<p>If this policy changes, we’ll update the date above, and the app will show it with an update. If Aurel ever started collecting new information, we would ask you first.</p>
<h3>11. Contact</h3>
<p>Aurel is made in Ontario, Canada. Questions about privacy, or a request to delete your waitlist email: <b>{LEGAL_EMAIL}</b>. You keep every right that Canada’s privacy law (PIPEDA) and the law where you live give you.</p>
</article>

<article class="lg-doc" id="terms">
<h2>Terms of Use</h2>
<p class="lg-meta">Effective December 22, 2026</p>
<h3>1. Agreement</h3><p>By installing or using Aurel, or using this website, you agree to these Terms and our Privacy Policy. If you don’t agree, please don’t use them.</p>
<h3>2. Who can use Aurel</h3><p>You must be at least 13. If you’re under the age of majority where you live, you may use Aurel with a parent or guardian’s involvement.</p>
<h3>3. Your licence</h3><p>Aurel is free. You get a personal, non-exclusive, non-transferable licence to install and use Aurel on Macs you own or control. You may not sell, rent or redistribute Aurel, or remove its notices. Open-source parts of Aurel come with their own licences, listed inside the app, and nothing here limits them.</p>
<h3>4. Your stuff</h3><p>Everything you make in Aurel, like to-dos, notes, goals and check-ins, is yours and stays on your Mac. We don’t get a copy.</p>
<h3>5. Other services and websites</h3><p>Aurel lets you visit websites and connect services run by others, including Google, Edsby, Apple and Anthropic. Those follow their own terms. You’re responsible for following the rules of any account you connect, including your school’s.</p>
<h3>6. Use it fairly</h3><p>Don’t use Aurel to break the law, to get into accounts or systems you aren’t allowed to use, or to break your school’s academic integrity rules.</p>
<h3>7. Check the source</h3><p>Due dates, grades, timetables, mail, weather and study plans are shown to help you, but they can be late, incomplete or wrong. Always check the original, especially for school deadlines.</p>
<h3>8. Feedback</h3><p>If you send us ideas or feedback, we may use them to improve Aurel without owing you anything.</p>
<h3>9. No warranty</h3><p>Aurel is provided “as is” and “as available”, without warranties of any kind, to the fullest extent the law allows. Ad and dangerous-site blocking lower risk but can’t catch everything.</p>
<h3>10. Limits on liability</h3><p>To the fullest extent the law allows, Aurel’s team isn’t liable for indirect or consequential losses, including lost data, grades or profits. Because Aurel is free, our total liability for any claim is limited to CAD $20. Some places don’t allow these limits, so they may not all apply to you, and nothing here limits your consumer rights.</p>
<h3>11. Updates and ending</h3><p>We may update, change or stop Aurel at any time. You can stop using it any time by deleting it. These Terms end automatically if you break them.</p>
<h3>12. Governing law</h3><p>These Terms are governed by the laws of Ontario and the federal laws of Canada that apply there, and disputes go to the courts of Ontario, unless the law where you live says otherwise.</p>
<h3>13. Changes</h3><p>We may update these Terms and will change the date above when we do. If you keep using Aurel after that, you accept the new Terms.</p>
<h3>14. Contact</h3><p>Questions about these Terms: <b>{LEGAL_EMAIL}</b>.</p>
</article>

<article class="lg-doc" id="trademarks">
<h2>Trademarks</h2>
<p>Aurel is an independent project. It isn’t affiliated with, endorsed by or sponsored by Google, Edsby (CoreFour Inc.), Apple, Anthropic, Open-Meteo or any school. Google, Gmail, Google Calendar and Google Classroom are trademarks of Google LLC. Edsby is a trademark of CoreFour Inc. Apple, Mac and macOS are trademarks of Apple Inc. Claude and Anthropic are trademarks of Anthropic PBC.</p>
</article>
</div></section>
'''

NEXT_DONE = [(x['title'], x['text']) for x in C['whats_next']['just_shipped']]
NEXT_UP = [(x['title'], x['text']) for x in C['whats_next']['up_next']]
CHK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
nxt = f'''
<style>
.nx{{max-width:1000px !important;padding-top:30px;padding-bottom:90px}}
.nx-cols{{display:grid;grid-template-columns:1fr 1fr;gap:22px}}
@media (max-width:820px){{.nx-cols{{grid-template-columns:1fr}}}}
.nx-col{{border-radius:26px;padding:28px;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.08)}}
.nx-col h2{{font:600 28px/1.1 Inter,-apple-system,sans-serif !important;letter-spacing:-.03em;color:#A6BCF6;margin:0 0 6px}}
.nx-col>p{{color:rgba(238,240,246,.55);margin:0 0 18px;font-size:15px}}
.nx-li{{display:flex;gap:14px;padding:14px 0;border-top:1px solid rgba(255,255,255,.06)}}
.nx-li b{{display:block;color:#fff;font-weight:600;font-size:16px}}
.nx-li span{{color:rgba(238,240,246,.62);font-size:14.5px;line-height:1.5}}
.nx-ck{{flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:#3C5FD8;color:#fff}}
.nx-ck svg{{width:15px;height:15px}}
.nx-dot{{flex:none;width:26px;height:26px;border-radius:50%;border:2px dashed rgba(166,188,246,.45)}}
.nx-fb{{margin-top:22px;border-radius:26px;padding:32px;background:linear-gradient(135deg,rgba(60,95,216,.16),rgba(166,188,246,.06));border:1px solid rgba(166,188,246,.22);text-align:center}}
.nx-fb h2{{font:600 30px/1.1 Inter,-apple-system,sans-serif !important;letter-spacing:-.03em;color:#fff;margin:0 0 8px}}
.nx-fb p{{color:rgba(238,240,246,.65);margin:0 0 18px}}
.nx-fb form{{max-width:620px;margin:0 auto;display:grid;gap:12px}}
.nx-fb textarea{{min-height:130px;resize:vertical;border-radius:18px;border:1px solid rgba(255,255,255,.12);background:rgba(10,12,20,.55);color:#fff;font:15px/1.55 Inter,sans-serif;padding:16px 18px;outline:0}}
.nx-fb textarea:focus{{border-color:#A6BCF6;box-shadow:0 0 0 3px rgba(166,188,246,.18)}}
.nx-fb button{{justify-self:center;border:0;border-radius:999px;padding:13px 26px;font:600 15px Inter,sans-serif;color:#fff;background:#3C5FD8;cursor:pointer;transition:transform .15s,background .2s}}
.nx-fb button:hover{{background:#4a6ce6;transform:translateY(-1px)}}
.nx-fb small{{color:rgba(238,240,246,.45)}}
</style>
<section class="page-hero"><div class="wrap">
  <span class="label blue">{E(C["pages"]["next"]["label"])}</span>
  <h1>{E(C["pages"]["next"]["headline"])} <em>{E(C["pages"]["next"]["headline_accent"])}</em></h1>
  <p class="lede">{E(C["pages"]["next"]["intro"])}</p>
</div></section>
<section class="rule"><div class="wrap nx">
  <div class="nx-cols">
    <div class="nx-col" data-reveal><h2>Just shipped</h2><p>Already in Aurel.</p>
      {''.join(f'<div class="nx-li"><i class="nx-ck">{CHK}</i><div><b>{E(t)}</b><span>{E(d)}</span></div></div>' for t,d in NEXT_DONE)}
    </div>
    <div class="nx-col" data-reveal><h2>Up next</h2><p>What we’re building now.</p>
      {''.join(f'<div class="nx-li"><i class="nx-dot"></i><div><b>{E(t)}</b><span>{E(d)}</span></div></div>' for t,d in NEXT_UP)}
    </div>
  </div>
  <div class="nx-fb" id="feedback" data-reveal>
    <h2>What should we add?</h2>
    <p>Tell us the one thing that would make Aurel better for you. We read every idea.</p>
    <form id="nxForm"><textarea id="nxIdea" required placeholder="I wish Aurel could…"></textarea><button type="submit">Send your idea</button><small>Opens your email app with your idea ready to send to aurelbrowser@gmail.com.</small></form>
  </div>
</div></section>
<script>document.getElementById('nxForm').addEventListener('submit',function(e){{e.preventDefault();var t=document.getElementById('nxIdea').value.trim();if(!t)return;location.href='mailto:aurelbrowser@gmail.com?subject='+encodeURIComponent('Idea for Aurel')+'&body='+encodeURIComponent(t);}});</script>
'''

PAGES = {
  'health.html': ('Health · Aurel', 'Water, sleep, habits and mood, built into the browser for students. Private, gentle and on your Mac.', health),
  'next.html': ('What’s next · Aurel', 'What just shipped in Aurel, what’s coming next, and a box to share your ideas.', nxt),
  'legal.html': ('Privacy Policy & Terms · Aurel', 'Aurel’s Privacy Policy and Terms of Use. Your stuff stays on your Mac.', legal),
  'index.html': ('Aurel · Your digital desk, finally cleared', 'Aurel is a Mac browser that puts what’s due, your classes and the mail that matters in one calm view. Coming soon. Join the waitlist.', home),
  'browser.html': ('The browser · Aurel', 'A calm Home that briefs you, an address bar that answers you, Spaces, and tabs that tidy themselves.', browser),
  'study.html': ('Study · Aurel', 'Plan My Week, every assignment caught, grades, Focus mode and a full research kit.', study),
  'tv.html': ('Aurel TV', 'A calm home screen for your TV with your day, your to-dos and your Focus sessions from Aurel.', tv),
  'work.html': ('For work · Aurel', 'Clients, jobs, invoices and earnings in one place. Run your business from a tab.', work),
  'privacy.html': ('Privacy · Aurel', 'Your day stays on your Mac. Read-only access, trackers blocked, Touch ID and a parent lock.', privacy),
}
for f, (t, d, b) in PAGES.items():
    (OUT / f).write_text(page(f, t, d, b), encoding='utf-8')
(OUT / '.nojekyll').write_text('')
print('built', len(PAGES), 'pages')
