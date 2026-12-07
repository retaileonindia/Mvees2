import json, os, html
SITE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
URL = 'https://mvees2.vercel.app'
e = html.escape

P = [
  dict(id='su', slug='hybrid-sunscreen', name='Hybrid Sunscreen', cat='skin', price=799, size='50 ml', img='/img/img02.webp', hero='/img/img01.webp',
       one='SPF 50 · PA++++ · sunscreen and moisturiser in one', key='Broad-spectrum UV filters in a moisturising base', texture='Light lotion',
       benefits=['Repair', 'Shield', 'Hydrate'],
       desc='A sunscreen and a moisturiser in one considered step. SPF 50 and PA++++ protection in a light, hydrating texture, made for everyday Indian sun.',
       how=['Apply as the final step of your morning routine.', 'Use two finger-lengths for the face and neck.', 'Reapply every two to three hours when outdoors.']),
  dict(id='cl', slug='gel-cleanser', name='Gentle Barrier Gel Cleanser', cat='skin', price=449, size='50 ml', img='/img/img03.webp',
       one='A soft gel that cleanses without tightness', key='Barrier-friendly gel base', texture='Clear gel', benefits=['Cleanse', 'Protect', 'Hydrate'],
       desc='A soft, clear gel that lifts away oil, dust and sunscreen while respecting the skin barrier. Skin is left clean and comfortable, never tight.',
       how=['Wet the face with lukewarm water.', 'Massage one pump over the skin for thirty seconds.', 'Rinse and pat dry. Morning and evening.']),
  dict(id='ni', slug='niacinamide-serum', name='Niacinamide Anti-Stress Neuro Serum', cat='skin', price=649, size='30 ml', img='/img/img04.webp',
       one='Calms, balances and refines', key='Niacinamide (vitamin B3)', texture='Water-light serum', benefits=['Calm', 'Balance', 'Brighten'],
       desc='A water-light serum for skin under daily stress. Niacinamide helps calm, balance oil and refine the look of pores over time.',
       how=['After cleansing, apply two to three drops.', 'Press gently into the face and neck.', 'Follow with sunscreen in the morning.']),
  dict(id='gl', slug='glutathione-serum', name='Glutathione Brightening Serum', cat='skin', price=699, size='30 ml', img='/img/img05.webp',
       one='For brightness and an even tone', key='Glutathione', texture='Silken serum', benefits=['Brighten', 'Even tone', 'Glow'],
       desc='A silken evening serum that helps soften dullness and even the look of skin tone, for a quiet, healthy radiance.',
       how=['Use in the evening after cleansing.', 'Apply two to three drops and press in.', 'Wear sunscreen every morning.']),
  dict(id='fw', slug='kumkumadi-face-wash', name='Kumkumadi Face Wash', cat='ayur', price=299, size='', img='',
       one='A golden, gentle daily wash', key='Kumkumadi blend', texture='Golden gel', benefits=['Cleanse', 'Brighten', 'Glow'],
       desc='Inspired by the classic Kumkumadi ritual, a gentle daily wash that leaves skin clean and luminous.',
       how=['Wet the face.', 'Massage a small amount for thirty seconds.', 'Rinse well.']),
  dict(id='oil', slug='kumkumadi-oil', name='Kumkumadi Oil', cat='ayur', price=599, size='', img='',
       one='A traditional radiance oil for the night', key='Kumkumadi blend', texture='Golden oil', benefits=['Nourish', 'Radiance', 'Even tone'],
       desc='A traditional Kumkumadi face oil for nourished, radiant skin. A slow ritual for the end of the day.',
       how=['Warm two to three drops between the palms.', 'Press onto clean skin in the evening.', 'Massage upward for a minute.']),
  dict(id='rose', slug='rose-mist', name='Rose Mist', cat='ayur', price=249, size='', img='',
       one='A fresh rose veil, any time of day', key='Rose', texture='Fine mist', benefits=['Refresh', 'Hydrate', 'Soothe'],
       desc='A light rose mist to refresh and hydrate the skin, morning, afternoon or before sleep.',
       how=['Close the eyes.', 'Mist two or three times from arm\'s length.', 'Let it settle, or press in.']),
  dict(id='bw', slug='body-wash', name='Body Wash', cat='ayur', price=349, size='', img='',
       one='Gentle daily cleansing for soft skin', key='Botanical extracts', texture='Rich gel', benefits=['Cleanse', 'Soften', 'Refresh'],
       desc='A gentle, Ayurveda-inspired body wash for soft, fresh skin every day.',
       how=['Apply to a loofah or wet palms.', 'Work into a lather.', 'Rinse well.']),
  dict(id='ms', slug='magical-soap', name='Magical Soap', cat='ayur', price=199, size='100 g', img='',
       one='For soft, clean and refreshed skin', key='Botanical blend', texture='Creamy lather', benefits=['Cleanse', 'Refresh', 'Brighten'],
       desc='A bar for face and body that leaves skin soft, clean and refreshed.',
       how=['Lather between wet hands.', 'Massage onto face or body.', 'Rinse, and keep the bar dry between uses.']),
  dict(id='ds', slug='derma-soap', name='Derma Soap', cat='ayur', price=199, size='100 g', img='',
       one='For healthy, clear and balanced skin', key='Botanical blend', texture='Clean lather', benefits=['Deep cleanse', 'Balance', 'Protect'],
       desc='A deep-cleansing bar that helps keep skin clear, balanced and protected.',
       how=['Lather between wet hands.', 'Massage gently onto the skin.', 'Rinse and pat dry.']),
]
BY = {p['id']: p for p in P}
inr = lambda n: '₹' + f'{n:,}'

ICON = {
 'search': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg>',
 'bag': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1 12H6z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/></svg>',
 'menu': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>',
}

def shell(title, desc, body, active='', path='/', extra_head='', solid=False):
    nav = [('Shop', '/shop'), ('Skincare', '/shop?c=skin'), ('Ayurveda', '/ayurveda'), ('Our story', '/about')]
    links = ''.join(f'<a href="{h}"' + (' aria-current="page"' if n == active else '') + f'>{n}</a>' for n, h in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="MVees"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{URL}/img/img02.webp">
<meta name="theme-color" content="#0B0B0A">
<link rel="preload" href="/fonts/bodoni.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/rich.css">
{extra_head}
</head>
<body{' data-solid="1"' if solid else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap in">
  <nav aria-label="Main">{links}</nav>
  <button class="ibtn menu-btn" type="button" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
  <a class="logo" href="/" aria-label="MVees home">MVees</a>
  <div class="tools">
    <button class="ibtn" type="button" data-open="search" aria-label="Search">{ICON['search']}<span class="t">Search</span></button>
    <button class="ibtn" type="button" data-open="bag" aria-label="Bag">{ICON['bag']}<span class="t">Bag</span><span class="count" aria-label="items in bag"></span></button>
  </div>
</div></header>
<nav class="mnav" aria-label="Mobile">{links}<a href="/bag">Bag</a></nav>
<div class="scrim" id="scrim"></div>
<div class="search" id="search" role="dialog" aria-label="Search"><div class="wrap" style="padding:0">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px"><label class="small" for="q">Search the collection</label><button class="link" type="button" data-close>Close</button></div>
  <input id="q" type="search" placeholder="Sunscreen, serum, rose…" autocomplete="off"><div class="results"></div>
</div></div>
<aside class="drawer" id="drawer" aria-label="Bag" aria-hidden="true">
  <div class="hd"><h2>Your bag</h2><button class="link" type="button" data-close>Close</button></div>
  <div class="bd"></div>
  <div class="ft"><div class="row"><span>Subtotal</span><span class="sub"></span></div><p class="small" style="margin:0 0 16px">Taxes included. Shipping calculated at checkout.</p><a class="btn block" href="/bag">Checkout</a></div>
</aside>
<main id="main">
{body}
</main>
<footer><div class="mandala" aria-hidden="true"><img src="/img/mandala.svg" alt="" loading="lazy"></div><div class="wrap">
  <div class="cols">
    <div><p class="small" style="max-width:320px">MVees makes a small, considered range of skincare and Ayurvedic rituals in India, for Indian skin and Indian sun.</p></div>
    <div><h4>Shop</h4><ul><li><a href="/shop?c=skin">Skincare</a></li><li><a href="/ayurveda">Ayurveda</a></li><li><a href="/shop">All products</a></li></ul></div>
    <div><h4>MVees</h4><ul><li><a href="/about">Our story</a></li><li><a href="/#ritual">The ritual</a></li><li><a href="/#find">Find your routine</a></li></ul></div>
    <div><h4>Help</h4><ul><li><a href="/bag">Your bag</a></li><li><a href="/about#care">Shipping and returns</a></li><li><a href="/about#contact">Contact</a></li></ul></div>
  </div>
  <div class="mark" aria-hidden="true">MVees</div>
  <div class="legal"><span>© 2026 MVees. Made in India.</span><span>Privacy · Terms</span></div>
</div></footer>
<script>window.MV_PRODUCTS={json.dumps({p['id']: dict(id=p['id'], slug=p['slug'], name=p['name'], cat=p['cat'], price=p['price'], size=p['size'], img=p['img'], one=p['one'], key=p['key']) for p in P}, ensure_ascii=False)};</script>
<div id="veil" aria-hidden="true"></div>
<script src="/assets/site.js" defer></script>
<script src="/assets/rich.js" defer></script>
</body>
</html>
'''

def pic(p, cls='pic', label=None):
    if p['img']:
        return f'<div class="{cls}"><img src="{p["img"]}" alt="{e(p["name"])}" loading="lazy" width="1200" height="1200"></div>'
    return f'<div class="ph" style="aspect-ratio:4/5"><span>{e(label or p["name"])}<br>photograph to come</span></div>'

def card(p):
    tag = '<span class="tag">New</span>' if p['id'] == 'gl' else ''
    return f'''<article class="card rv" data-id="{p['id']}">
  <div class="pic-wrap" style="position:relative"><a href="/products/{p['slug']}" style="position:relative;display:block">{tag}{pic(p)}</a><button class="qa" type="button" data-add="{p['id']}">Quick add</button></div>
  <div class="meta"><h3><a href="/products/{p['slug']}" style="text-decoration:none">{e(p['name'])}</a></h3><span class="price">{inr(p['price'])}</span></div>
  <p class="one">{e(p['one'])}</p>
  <button class="link add" type="button" data-add="{p['id']}">Add to bag</button>
</article>'''

def write(path, s):
    full = os.path.join(SITE, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)
    print(path, len(s))

# ---------------- HOME
skin = [BY[k] for k in ['su', 'cl', 'ni', 'gl']]
def stepr(n, p, why, when):
    return f'<div class="step"><span class="n">{n}</span><h3><a href="/products/{p["slug"]}" style="text-decoration:none">{e(p["name"])}</a></h3><p>{why}</p><span class="when">{when}</span></div>'
MAND = '<div class="mandala" aria-hidden="true"><img src="/img/mandala.svg" alt=""></div>'
def gc(p, i):
    return f'''<a class="gc" href="/products/{p['slug']}" data-id="{p['id']}">
  <div class="im"><img src="{p['img']}" alt="{e(p['name'])}" loading="lazy" width="1200" height="1200" draggable="false"></div>
  <button class="qa" type="button" data-add="{p['id']}">Quick add · {inr(p['price'])}</button>
  <div class="cap"><div><h3>{e(p['name'])}</h3><p>{e(p['one'])}</p></div><span class="small">0{i}</span></div>
</a>'''
def lq(i, name, role, text, small, c, on=False):
    return f'''<button type="button" class="lq{' on' if on else ''}" style="--c1:{c[0]};--c2:{c[1]};--c3:{c[2]}" aria-expanded="{'true' if on else 'false'}">
  <span class="fluid" aria-hidden="true"></span><span class="grain" aria-hidden="true"></span>
  <span class="no">0{i}</span><span class="vt">{name}</span>
  <span class="tx"><span class="label">{role}</span><h3>{name}</h3><p>{text}</p><small>{small}</small></span>
</button>'''
def ch(side, k, title, text, i):
    return f'<div class="ch {side}" data-ch="{i}"><span class="k">{k}</span><h3>{title}</h3><p>{text}</p></div>'
def stepi(n, p, why, when):
    im = f'<img src="{p["img"]}" alt="" loading="lazy">' if p['img'] else '<div class="ph" style="height:100%;border:0"><span>photograph to come</span></div>'
    return f'<div class="step"><div class="ic">{im}</div><span class="n">{n}</span><h3><a href="/products/{p["slug"]}" style="text-decoration:none">{e(p["name"])}</a></h3><p>{why}</p><span class="when">{when}</span></div>'
IC = {
 'ship': '<svg viewBox="0 0 32 32"><path d="M3 9h16v13H3zM19 13h6l4 5v4h-10"/><circle cx="9" cy="24" r="2.5"/><circle cx="24" cy="24" r="2.5"/></svg>',
 'gift': '<svg viewBox="0 0 32 32"><path d="M5 13h22v5H5zM7 18h18v10H7zM16 13v15M16 13c-3-6-9-5-7-1 1 1 4 1 7 1zm0 0c3-6 9-5 7-1-1 1-4 1-7 1z"/></svg>',
 'leaf': '<svg viewBox="0 0 32 32"><path d="M6 26C6 12 14 6 27 5c0 13-6 21-20 21zM6 26l12-12"/></svg>',
 'talk': '<svg viewBox="0 0 32 32"><path d="M5 7h22v15H13l-6 5v-5H5z"/><path d="M10 13h12M10 17h8"/></svg>'}
home = f'''
<div id="intro" aria-hidden="true"><span class="w silver-text">MVees</span><span class="ln"></span></div>

<section class="xhero" id="top">
  <canvas class="motes" aria-hidden="true"></canvas>
  {MAND}
  <div class="wrap g">
    <div>
      <p class="label fadein">Hybrid Sunscreen · SPF 50 · PA++++</p>
      <h1><span class="mask-line"><span>Made for the</span></span><span class="mask-line"><span><em class="silver-text">Indian sun.</em></span></span></h1>
      <p class="lede fadein" style="margin:28px 0 36px;max-width:30em">A sunscreen and a moisturiser in one quiet step. Light enough for every day, considered enough for dhoop at its strongest.</p>
      <div class="ctas fadein"><a class="btn" href="/products/hybrid-sunscreen">Discover · {inr(799)}</a><a class="link" href="#find">Find your routine</a></div>
    </div>
    <div class="xb" id="xb"><span class="floor" aria-hidden="true"></span><img src="/img/img01.webp" alt="MVees Hybrid Sunscreen, 50 ml" width="800" height="1966" fetchpriority="high" draggable="false"><span class="sweep" aria-hidden="true"></span></div>
  </div>
  <span class="dragnote" aria-hidden="true">Drag to turn</span>
  <span class="hint" aria-hidden="true">Scroll<i></i></span>
</section>

<section class="story" id="story" aria-label="The Hybrid Sunscreen, in four parts">
  <div class="pin">
    <div class="glow-s" aria-hidden="true"></div><div class="glow-g" aria-hidden="true"></div>
    {MAND}
    <div class="sb"><img src="/img/img01.webp" alt="" width="800" height="1966" loading="lazy"><span class="sweep" aria-hidden="true"></span></div>
    {ch('l', 'One', 'SPF 50', 'Broad protection from the burning rays of a long Indian afternoon.', 0)}
    {ch('r', 'Two', 'PA<span class="pp">++++</span>', 'The highest grade of UVA protection, against the rays that age skin quietly.', 1)}
    {ch('l', 'Three', 'Moisture, built in', 'A sunscreen and a moisturiser in one step, so the morning stays short.', 2)}
    {ch('r', 'Four', 'Every single day', 'Light enough to forget you are wearing it. Cloudy days included.', 3)}
    <div class="rail" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  </div>
</section>

<section class="sec" id="collection"><div class="wrap gal-head">
    <div><p class="label">The skincare collection</p><h2 class="rv">Four essentials.<br><em>Nothing more.</em></h2></div>
    <div class="gal-ctl"><button type="button" data-g="-1" aria-label="Previous">←</button><span class="ct" id="gct">01 / 04</span><button type="button" data-g="1" aria-label="Next">→</button></div>
  </div>
  <div class="hrail" id="hrail">{''.join(gc(p, i+1) for i, p in enumerate(skin))}
    <a class="gc end" href="/shop"><div><p class="label">The full collection</p><h3 style="font-size:clamp(30px,3vw,44px);margin:12px 0 22px">Ten products,<br><em>one philosophy.</em></h3><span class="btn ghost">View all</span></div></a>
  </div>
</section>

<section class="sec" id="inside" style="padding-top:0"><div class="wrap">
  <div style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:40px">
    <div><p class="label">What goes inside</p><h2 class="rv">Ingredients you<br>can <em>read.</em></h2></div>
    <p class="small" style="max-width:26em">One hero ingredient per formula, chosen for a single purpose. Open each to see what it does.</p>
  </div>
  <div class="liquids" data-liquids>
    {lq(1, 'Niacinamide', 'Neuro Serum', 'Calms, balances and steadies skin that is stressed by heat, screens and late nights.', 'In the Niacinamide Anti-Stress Neuro Serum', ('rgba(150,190,210,.55)', 'rgba(70,110,140,.6)', 'rgba(210,225,230,.35)'), True)}
    {lq(2, 'Glutathione', 'Brightening Serum', 'Brightens and evens tone over weeks of steady use, not overnight.', 'In the Glutathione Brightening Serum', ('rgba(232,200,140,.6)', 'rgba(170,120,60,.55)', 'rgba(250,235,200,.35)'))}
    {lq(3, 'UV filters', 'Hybrid Sunscreen', 'Broad-spectrum filters for SPF 50 and PA++++, in a moisturising base.', 'In the Hybrid Sunscreen', ('rgba(220,220,215,.5)', 'rgba(140,140,135,.5)', 'rgba(255,255,250,.3)'))}
    {lq(4, 'Kumkumadi', 'Ayurvedic blend', 'A classic radiance blend built around saffron, used in Ayurveda for centuries.', 'In the Kumkumadi Oil and Face Wash', ('rgba(220,140,50,.6)', 'rgba(150,50,30,.55)', 'rgba(240,190,100,.4)'))}
  </div>
</div></section>

<section class="sec rit2" id="ritual" data-mode="am">
  <div class="stars" aria-hidden="true"></div><div class="sky" aria-hidden="true"></div>
  <span class="clock" aria-hidden="true" id="rclock">7:00</span>
  <div class="wrap">
    <p class="label">The ritual</p>
    <h2 class="rv">Two and a half minutes,<br><em>morning and night.</em></h2>
    <div class="tabs" role="tablist" data-tabs><button type="button" role="tab" data-tab="am" aria-selected="true">Morning</button><button type="button" role="tab" data-tab="pm" aria-selected="false">Evening</button></div>
    <div class="steps" data-panel="am">{stepi('One', BY['cl'], 'Cleanse gently. Skin should feel soft afterwards, never tight.', '30 seconds')}{stepi('Two', BY['ni'], 'Two or three drops to calm and balance before the day begins.', '1 minute')}{stepi('Three', BY['su'], 'Protection and moisture in one step. Every morning, even when it is cloudy.', '1 minute')}</div>
    <div class="steps" data-panel="pm" hidden>{stepi('One', BY['cl'], 'Remove the day: sunscreen, dust and the commute.', '30 seconds')}{stepi('Two', BY['gl'], 'An evening serum that works quietly while you sleep.', '1 minute')}{stepi('Three', BY['oil'], 'For a slower night, three drops of Kumkumadi oil pressed into the skin.', '1 minute')}</div>
  </div>
</section>

<section style="padding:clamp(70px,9vw,120px) 0"><div class="wrap">
  <div class="promise">
    <div class="rv">{IC['ship']}<h3>Complimentary shipping</h3><p>On orders above {inr(999)}, anywhere in India.</p></div>
    <div class="rv d1">{IC['leaf']}<h3>A sample in every order</h3><p>Try something new with each delivery.</p></div>
    <div class="rv d2">{IC['gift']}<h3>Gift wrapping</h3><p>With a handwritten note, on request.</p></div>
    <div class="rv d2">{IC['talk']}<h3>Speak to us</h3><p>Questions about your skin, answered on WhatsApp.</p></div>
  </div>
</div></section>

<section class="sec" id="find" style="padding-top:0"><div class="wrap">
  <div class="qsplit">
    <div class="qi reveal-img"><img src="/img/img03.webp" alt="Gentle Barrier Gel Cleanser" loading="lazy"></div>
    <div class="qside"><p class="label">Find your routine</p><h2 class="rv">Three questions.<br><em>One routine.</em></h2><div class="quiz" id="quiz-box" aria-live="polite"><p class="small">The quiz needs JavaScript to run.</p></div></div>
  </div>
</div></section>

<section class="sec ayur2" id="ayur">
  <svg class="threads" viewBox="0 0 1440 800" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="saff" x1="0" x2="1"><stop offset="0" stop-color="#C9913F" stop-opacity="0"/><stop offset=".5" stop-color="#E8B86A"/><stop offset="1" stop-color="#C9913F" stop-opacity="0"/></linearGradient></defs>
    <path d="M-50 620C300 480 520 700 820 520S1260 300 1500 380"/><path d="M-50 300C260 380 480 160 760 260S1200 520 1500 420"/><path d="M-50 720C380 640 600 560 900 640S1300 700 1500 600"/><path d="M-50 160C300 120 640 260 980 160S1340 80 1500 120"/></svg>
  <div class="wrap">
    <p class="label">Also from MVees</p>
    <h2 class="big rv">Kumkumadi</h2>
    <p class="lede rv d1" style="max-width:34em;margin-top:24px">The slower side of MVees. Saffron-led Kumkumadi for the face, a rose mist for the afternoon, and gentle bars for face and body.</p>
    <div class="three">{''.join(f'<a class="rv" href="/products/{BY[k]["slug"]}"><div class="ph"><span>{e(BY[k]["name"])}<br>photograph to come</span></div><h3>{e(BY[k]["name"])}</h3><p class="small" style="margin:6px 0 0">{inr(BY[k]["price"])}</p></a>' for k in ['fw', 'oil', 'rose'])}</div>
    <a class="btn ghost" href="/ayurveda">Explore all six rituals</a>
  </div>
</section>

<section class="sec"><div class="wrap split">
  <div class="pic reveal-img" style="aspect-ratio:4/5"><img src="/img/img05.webp" alt="Glutathione serum" loading="lazy" width="1200" height="1200" style="height:100%;object-fit:cover"></div>
  <div class="note" style="text-align:left;margin:0">
    <p class="label">A note from us</p>
    <p class="big rv" style="font-size:clamp(28px,3vw,44px)">We wanted fewer steps, honest labels and packaging you would leave out on the shelf. So we made a small range that does each thing properly, and wrapped it in the mandala, an old symbol of balance.</p>
    <p class="sig" style="text-align:left">The MVees team</p>
  </div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap news">
  <div><h2>Letters from MVees</h2><p class="small" style="margin-top:14px">New products, restocks and the occasional ritual. Join and receive 10% off your first order.</p></div>
  <form data-news><label class="sr" for="ne">Email address</label><input id="ne" type="email" placeholder="Email address" required autocomplete="email"><button type="submit">Subscribe</button></form>
</div></section>
'''
write('index.html', shell('MVees · Skincare made for the Indian sun', 'Hybrid Sunscreen SPF 50 PA++++, a gentle gel cleanser and two targeted serums, plus Ayurvedic rituals. Made in India.', home, path='/'))

# ---------------- SHOP
shop = f'''
<section class="phead lux"><div class="mandala" aria-hidden="true"><img src="/img/mandala.svg" alt=""></div><div class="wrap">
  <p class="crumb"><a href="/">Home</a> · Shop</p>
  <h1>The collection</h1>
  <p class="lede" style="margin-top:20px">Four skincare essentials and six Ayurvedic rituals. Every product is made in India.</p>
</div></section>
<section style="padding-bottom:120px"><div class="wrap">
  <div class="filters">
    <div class="chips" role="group" aria-label="Category"><button class="chip" type="button" data-cat="all" aria-pressed="true">All</button><button class="chip" type="button" data-cat="skin" aria-pressed="false">Skincare</button><button class="chip" type="button" data-cat="ayur" aria-pressed="false">Ayurveda</button></div>
    <div style="display:flex;gap:16px;align-items:center"><span class="small" id="shop-count" aria-live="polite">10 products</span><label class="sr" for="sort">Sort</label><select id="sort"><option value="ours">Our selection</option><option value="low">Price, low to high</option><option value="high">Price, high to low</option></select></div>
  </div>
  <div class="grid" id="shop-grid">{''.join(card(p) for p in P)}</div>
</div></section>
'''
write('shop.html', shell('Shop · MVees', 'Shop the MVees collection: skincare essentials and Ayurvedic rituals, made in India.', shop, active='Shop', path='/shop', solid=True))

# ---------------- PRODUCT PAGES
for p in P:
    tex = {'su': 'IMG 06', 'cl': 'IMG 07', 'ni': 'IMG 08', 'gl': 'IMG 09'}.get(p['id'])
    main = f'<img src="{p["img"]}" alt="{e(p["name"])}" width="1200" height="1200">' if p['img'] else f'<div class="ph"><span>{e(p["name"])}<br>photograph to come</span></div>'
    t2 = f'<div class="ph"><span>{e(p["texture"])}</span></div>'
    t3 = '<div class="ph"><span>In use</span></div>'
    pairs = [BY[k] for k in (['cl', 'ni', 'su', 'gl'] if p['cat'] == 'skin' else ['fw', 'oil', 'rose', 'bw', 'ms', 'ds']) if k != p['id']][:3]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p['name'], "brand": {"@type": "Brand", "name": "MVees"}, "description": p['desc'],
          "image": [URL + (p['img'] or '/img/img02.webp')], "offers": {"@type": "Offer", "priceCurrency": "INR", "price": str(p['price']), "url": f"{URL}/products/{p['slug']}"}}
    body = f'''
<section class="pdp"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> · <a href="/{'shop?c=skin' if p['cat']=='skin' else 'ayurveda'}">{'Skincare' if p['cat']=='skin' else 'Ayurveda'}</a> · {e(p['name'])}</p>
  <div class="g">
    <div class="gallery">
      <div class="main">{main}</div>
      <div class="thumbs" role="group" aria-label="Product images">
        <button type="button" aria-pressed="true" aria-label="Product">{main}</button>
        <button type="button" aria-pressed="false" aria-label="Texture">{t2}</button>
        <button type="button" aria-pressed="false" aria-label="In use">{t3}</button>
      </div>
    </div>
    <div class="info">
      <h1>{e(p['name'])}</h1>
      <p class="lede">{e(p['desc'])}</p>
      <p class="price">{inr(p['price'])}</p>
      <p class="tax">{e(p['size']) + ' · ' if p['size'] else ''}Taxes included</p>
      <div class="benefits">{''.join(f'<span>{e(b)}</span>' for b in p['benefits'])}</div>
      <div class="buy">
        <div class="qty" aria-label="Quantity"><button type="button" data-pq="-1" aria-label="One less">−</button><span id="pqty">1</span><button type="button" data-pq="1" aria-label="One more">+</button></div>
        <button class="btn" type="button" id="padd" data-add="{p['id']}" data-n="1">Add to bag</button>
      </div>
      <div class="assure"><span>Complimentary shipping above {inr(999)}</span><span>Delivered in 3 to 5 working days</span><span>Unopened products can be returned within 7 days</span></div>
      <details open><summary>How to use</summary><div class="body"><ol>{''.join(f'<li>{e(s)}</li>' for s in p['how'])}</ol></div></details>
      <details><summary>Key ingredient</summary><div class="body"><p>{e(p['key'])}. Texture: {e(p['texture'].lower())}.</p></div></details>
      <details><summary>Full ingredients</summary><div class="body"><p>The complete ingredient list (INCI) is printed on the box. It will be added here shortly.</p></div></details>
      <details><summary>Delivery and returns</summary><div class="body"><p>Orders leave us within one to two working days and arrive in three to five. Shipping is complimentary above {inr(999)}. Unopened products may be returned within seven days.</p></div></details>
    </div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <div style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:40px"><h2>Pairs well with</h2><a class="link" href="/shop">View all</a></div>
  <div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))">{''.join(card(x) for x in pairs)}</div>
</div></section>
'''
    write(f'products/{p["slug"]}.html', shell(f'{p["name"]} · MVees', p['desc'], body, active='Shop', path=f'/products/{p["slug"]}', solid=True,
          extra_head=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'))

# ---------------- AYURVEDA
ay = [BY[k] for k in ['fw', 'oil', 'rose', 'bw', 'ms', 'ds']]
def rit(label, title, text, p, rev=False):
    return f'''<div class="split{' rev' if rev else ''}" style="margin-bottom:clamp(60px,8vw,120px)">
  {pic(p, label=p["name"])}
  <div><p class="label">{label}</p><h2 class="rv">{title}</h2><p class="lede rv d1" style="margin:22px 0 30px">{text}</p><a class="link" href="/products/{p['slug']}">Discover {e(p['name'])}</a></div>
</div>'''
ayb = f'''
<section class="phead ayur lux"><div class="mandala" aria-hidden="true"><img src="/img/mandala.svg" alt=""></div><div class="wrap">
  <p class="crumb"><a href="/">Home</a> · Ayurveda</p>
  <h1>The Ayurvedic <em style="color:var(--saffron)">rituals.</em></h1>
  <p class="lede" style="margin-top:20px">Time-honoured ingredients, prepared for modern days. Kumkumadi, rose and botanical blends for face and body.</p>
</div></section>
<section class="sec" style="padding-top:40px"><div class="wrap">
  {rit('Morning', 'Begin golden.', 'A gentle Kumkumadi wash to start the day, and a veil of rose mist before you leave the house.', BY['fw'])}
  {rit('Evening', 'A slower night.', 'Warm three drops of Kumkumadi oil between the palms and press into clean skin. That is the whole ritual.', BY['oil'], rev=True)}
  {rit('Bath', 'Soft, from head to toe.', 'A body wash for long showers, Magical Soap for everyday softness, and Derma Soap for a deeper clean.', BY['bw'])}
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div style="margin-bottom:50px"><p class="label">Shop Ayurveda</p><h2>Six rituals</h2></div>
  <div class="grid" style="grid-template-columns:repeat(3,minmax(0,1fr))">{''.join(card(p) for p in ay)}</div>
</div></section>
'''
write('ayurveda.html', shell('Ayurveda · MVees', 'Kumkumadi face wash and oil, rose mist, body wash and botanical soaps by MVees.', ayb.replace('grid-template-columns:repeat(3,minmax(0,1fr))', 'grid-template-columns:repeat(3,minmax(0,1fr))'), active='Ayurveda', path='/ayurveda', solid=True))

# ---------------- ABOUT
ab = f'''
<section class="phead lux"><div class="mandala" aria-hidden="true"><img src="/img/mandala.svg" alt=""></div><div class="wrap">
  <p class="crumb"><a href="/">Home</a> · Our story</p>
  <h1>Fewer steps.<br><em>Better ones.</em></h1>
</div></section>
<section class="sec" style="padding-top:30px"><div class="wrap split">
  <div class="ph rv" style="aspect-ratio:4/5"><span>Founder or studio portrait<br>photograph to come</span></div>
  <div>
    <p class="lede rv">MVees began with a simple wish: skincare that felt calm. Fewer steps, honest labels and objects beautiful enough to leave on the shelf.</p>
    <p class="rv d1" style="color:var(--bone2)">We make a small range in India, for Indian skin and Indian sun. Each formula is built around one purpose, and we would rather make a few things properly than many things well enough.</p>
    <p class="rv d1" style="color:var(--bone2)">Our packaging carries the mandala, an old symbol of balance and wholeness. Each ring connects to the next, like the steps of a good routine.</p>
  </div>
</div></section>
<section class="sec" style="background:var(--coal)"><div class="wrap">
  <p class="label">What we hold to</p>
  <h2 style="margin-bottom:50px">Our principles</h2>
  <div class="promise">
    <div><h3>A short routine</h3><p>Three steps cover the day. Nothing is added for its own sake.</p></div>
    <div><h3>Honest labels</h3><p>Every ingredient is listed on the pack, and we are happy to explain any of them.</p></div>
    <div><h3>No miracles</h3><p>Good skin is steady care, not overnight promises.</p></div>
    <div><h3>Made in India</h3><p>For Indian skin, weather and sun.</p></div>
  </div>
</div></section>
<section class="sec" id="care"><div class="wrap split">
  <div><p class="label">Care</p><h2>Shipping and returns</h2></div>
  <div><p style="color:var(--bone2)">Orders leave us within one to two working days and usually arrive in three to five. Shipping is complimentary on orders above {inr(999)}. Unopened products may be returned within seven days of delivery.</p></div>
</div></section>
<section class="sec" id="contact" style="padding-top:0"><div class="wrap split">
  <div><p class="label">Contact</p><h2>Speak to us</h2></div>
  <div><p style="color:var(--bone2)">For questions about an order or about your skin, write to us. Contact details will be added here.</p></div>
</div></section>
'''
write('about.html', shell('Our story · MVees', 'MVees makes a small, considered range of skincare and Ayurvedic rituals in India.', ab, active='Our story', path='/about', solid=True))

# ---------------- BAG
write('bag.html', shell('Your bag · MVees', 'Your MVees bag.', '<section class="phead" style="padding-bottom:120px"><div class="wrap" id="bag-page"><p class="small">Loading your bag…</p></div></section>', path='/bag', solid=True))
write('404.html', shell('Not found · MVees', 'Page not found.', '<section class="phead" style="padding-bottom:160px"><div class="wrap"><h1>This page has moved on.</h1><p class="lede" style="margin:20px 0 30px">Let us take you somewhere better.</p><a class="btn" href="/">Return home</a></div></section>', solid=True))
open(os.path.join(SITE, 'vercel.json'), 'w').write(json.dumps({"cleanUrls": True}))
open(os.path.join(SITE, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
urls = ['/', '/shop', '/ayurveda', '/about'] + [f'/products/{p["slug"]}' for p in P]
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{URL}{u}</loc></url>' for u in urls) + '</urlset>\n')
