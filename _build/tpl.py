"""Shared templates for the Ibom Air concept site."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,200..700;1,14..32,300..400&display=swap" rel="stylesheet">'

I = {  # 24px line icons
 'plane':'<g transform="translate(24 0) scale(-1 1)"><path d="M2 14l8-2 6-8h3l-3 8 5-1 2-3h1l-1 5 1 5h-1l-2-3-5-1 3 8h-3l-6-8-8-2z"/></g>',
 'doc':'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 'check':'<path d="M20 6L9 17l-5-5"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'bag':'<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M9 7V4h6v3"/>',
 'seat':'<path d="M6 3v10a3 3 0 003 3h8"/><path d="M6 21h12M17 16l1 5"/>',
 'hand':'<circle cx="12" cy="7" r="3"/><path d="M5 21v-2a7 7 0 0114 0v2"/>',
 'refund':'<path d="M3 12a9 9 0 109-9"/><path d="M3 4v5h5"/>',
 'ban':'<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/>',
 'q':'<circle cx="12" cy="12" r="9"/><path d="M9.1 9a3 3 0 015.8 1c0 2-3 3-3 3M12 17h.01"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
 'swap':'<path d="M7 7h13l-4-4M17 17H4l4 4"/>',
 'chev':'<path d="M6 9l6 6 6-6"/>',
 'left':'<path d="M15 6l-6 6 6 6"/>','right':'<path d="M9 6l6 6-6 6"/>',
 'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 'star':'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'book':'<path d="M4 4h6a3 3 0 013 3v13a2 2 0 00-2-2H4zM20 4h-6a3 3 0 00-3 3v13a2 2 0 012-2h7z"/>',
 'shield':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
 'wifi':'<path d="M2 9a15 15 0 0120 0M5 12.5a10 10 0 0114 0M8.5 16a5 5 0 017 0M12 20h.01"/>',
 'priority':'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
}
def ic(name, cls=''):
    return f'<svg viewBox="0 0 24 24" class="{cls}" aria-hidden="true">{I[name]}</svg>'

def ph(key, extra='', style=''):
    return f'<div class="ph {extra}" data-img="{key}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}></div>'

DEST = [
 # slug, name, iata, img, region, airport, tagline
 ('uyo','Uyo','QUO','uyo','Nigeria','Victor Attah International Airport','Home of Ibom Air'),
 ('lagos','Lagos','LOS','lagos','Nigeria','Murtala Muhammed International Airport','The commercial heart of Nigeria'),
 ('abuja','Abuja','ABV','abuja','Nigeria','Nnamdi Azikiwe International Airport','The capital, by the rock'),
 ('accra','Accra','ACC','accra','Ghana','Kotoka International Airport, Terminal 3','Our first international city'),
 ('calabar','Calabar','CBQ','calabar','Nigeria','Margaret Ekpo International Airport','Hill city on the river'),
 ('enugu','Enugu','ENU','enugu','Nigeria','Akanu Ibiam International Airport','The Coal City'),
 ('port-harcourt','Port Harcourt','PHC','ph','Nigeria','Port Harcourt International Airport','The Garden City'),
]

MEGA = [
 ('Book', 'book', [
   ('Plan a trip', [('Book a flight','/book'),('Flight status','/flight-status'),('Destinations','/destinations'),('Book online','/book/flights')]),
   ('Your booking', [('Manage booking','/manage-booking'),('Online check-in','/check-in'),('Boarding pass','/check-in/boarding-pass')]),
   ('Good to know', [('Baggage','/travel-information/baggage'),('Ticket changes','/travel-information/ticket-change-policy'),('Refunds','/travel-information/refund-policy')]),
  ], ('accra','Time to explore Accra','Uyo to Ghana\'s capital','/destinations/accra')),
 ('Destinations', 'dest', 'DEST', ('lagos','Lagos, the city that never sleeps','Fly Uyo to Lagos','/destinations/lagos')),
 ('Travel information', 'travel', [
   ('Before you fly', [('Online check-in','/travel-information/online-check-in'),('Baggage','/travel-information/baggage'),('Restricted items','/travel-information/restricted-items'),('Special assistance','/travel-information/assistance')]),
   ('In the air', [('On board','/travel-information/on-board'),('Fulcrum inflight magazine','/travel-information/fulcrum'),('FAQs','/faqs')]),
   ('Policies', [('Refund policy','/travel-information/refund-policy'),('Ticket change policy','/travel-information/ticket-change-policy'),('No-show policy','/travel-information/no-show-policy'),('Conditions of carriage','/travel-information/conditions-of-carriage'),('GDS policy','/travel-information/gds-policy'),('ADM policy','/travel-information/adm-policy')]),
  ], ('onboard','Comfort, considered','See what\'s on board','/travel-information/on-board')),
 ('Ibom Flyer', 'flyer', [
   ('Ibom Flyer', [('Overview','/ibom-flyer'),('Tiers & benefits','/ibom-flyer#tiers'),('Spend gold stars','/ibom-flyer#spend')]),
   ('Members', [('Log in','/account/login'),('Create an account','/account/create'),('My account','/ibom-flyer/account'),('Terms & conditions','/ibom-flyer/terms')]),
   ('', []),
  ], ('flyer','Fly more. Be known.','Join Ibom Flyer','/ibom-flyer')),
 ('About', 'about', [
   ('Ibom Air', [('Corporate profile','/about'),('On-time performance','/about/on-time-performance'),('News & updates','/about/news'),('The film','/film')]),
   ('Blog corner', [('All stories','/blog'),('Travel guides','/blog?c=Guides'),('Travel tips','/blog?c=Tips'),('Ibom Air news','/blog?c=News')]),
   ('Get in touch', [('Contact us','/contact'),('Feedback','/feedback'),('Careers','/about/careers')]),
  ], ('fleet','A world-class African regional airline','Corporate profile','/about')),
]

def mega_html(cur):
    out = []
    for label, key, cols, feat in MEGA:
        if cols == 'DEST':
            nig = [d for d in DEST if d[4]=='Nigeria']
            cols = [('Nigeria', [(d[1],f'/destinations/{d[0]}',d[2]) for d in nig[:3]]),
                    ('', [(d[1],f'/destinations/{d[0]}',d[2]) for d in nig[3:]]),
                    ('International', [('Accra','/destinations/accra','ACC'),('All destinations','/destinations','')])]
        colhtml = ''
        for h, links in cols:
            lis = ''.join(f'<li><a href="{l[1]}">{l[0]}{f" <small>{l[2]}</small>" if len(l)>2 and l[2] else ""}</a></li>' for l in links)
            colhtml += f'<div>{f"<h6>{h}</h6>" if h else "<h6>&nbsp;</h6>"}<ul>{lis}</ul></div>'
        fimg, ft, fs, fh = feat
        colhtml += f'<a class="mega-feature" href="{fh}">{ph(fimg)}<b>{ft}</b><span>{fs} →</span></a>'
        out.append(f'<li class="has-mega{" current" if key==cur else ""}"><button aria-expanded="false" aria-controls="mega-{key}">{label}{ic("chev")}</button><div class="mega" id="mega-{key}" role="region" aria-label="{label}"><div class="mega-in">{colhtml}</div></div></li>')
    return ''.join(out)

def drawer_html():
    out = []
    for label, key, cols, feat in MEGA:
        if cols == 'DEST':
            links = [(d[1], f'/destinations/{d[0]}') for d in DEST] + [('All destinations','/destinations')]
        else:
            links = [l for _, ls in cols for l in ls]
        out.append(f'<details><summary>{label}</summary><div>{"".join(f"<a href={chr(34)}{h}{chr(34)}>{t}</a>" for t,h,*_ in links)}</div></details>')
    return ''.join(out)

SOCIAL = {
 'Facebook':'<path d="M14 8h3V4h-3a4 4 0 00-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/>',
 'X':'<path d="M4 4l7 9-7 7h2l6-6 5 6h4l-7-9 6-7h-2l-5 5-4-5z"/>',
 'Instagram':'<path d="M7 3h10a4 4 0 014 4v10a4 4 0 01-4 4H7a4 4 0 01-4-4V7a4 4 0 014-4zm5 5a4 4 0 100 8 4 4 0 000-8zm5.5-1.5a1 1 0 100 2 1 1 0 000-2z"/>',
 'YouTube':'<path d="M21 8s0-2-2-2.5C17 5 12 5 12 5s-5 0-7 .5C3 6 3 8 3 8s-.5 2-.5 4 .5 4 .5 4 0 2 2 2.5c2 .5 7 .5 7 .5s5 0 7-.5c2-.5 2-2.5 2-2.5s.5-2 .5-4-.5-4-.5-4zM10 15V9l5 3z"/>',
 'LinkedIn':'<path d="M4 9h4v12H4zM6 3a2 2 0 110 4 2 2 0 010-4zM10 9h4v2c.6-1 2-2 4-2 3 0 4 2 4 5v7h-4v-6c0-2-1-3-2-3s-2 1-2 3v6h-4z"/>',
 'TikTok':'<path d="M14 3h3a4 4 0 004 4v3a7 7 0 01-4-1v6a6 6 0 11-6-6v3a3 3 0 103 3z"/>',
}

def header(cur, nav_right=None):
    auth_r = nav_right if nav_right else f'''<a class="icon-btn" href="/account/login" data-auth="login">{ic("user")}Log in</a>
    <a class="btn btn-green btn-sm" href="/account/create" data-auth="create">Create account</a>'''
    me_m = '<a class="nav-me-m" href="/ibom-flyer/account" aria-label="My account"><span class="av">AO</span></a>' if nav_right else ''
    d_auth = ('<a class="btn btn-line" href="/ibom-flyer/account">My account</a><a class="btn btn-green" href="/account/login" data-signout>Sign out</a>' if nav_right else
              '<a class="btn btn-line" href="/account/login">Log in</a><a class="btn btn-green" href="/account/create">Create account</a>')
    return f'''<a class="sr" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
  <a href="/" class="logo" aria-label="Ibom Air home"><img src="/assets/img/logo.png" alt="Ibom Air" width="116" height="38"></a>
  <ul class="menu">{mega_html(cur)}</ul>
  <div class="nav-r">
    <a class="icon-btn" href="/faqs">{ic("q")}<span class="t">Help</span></a>
    <button class="icon-btn" data-search-open aria-label="Search" aria-haspopup="dialog">{ic("search")}<span class="sr">Search</span></button>
    <button class="icon-btn" data-lang-open aria-haspopup="dialog" aria-expanded="false" aria-label="Language and currency">{ic("globe")}<span class="t" data-lang-label>NG · EN</span></button>
    <span class="nav-sep"></span>
    {auth_r}
  </div>
  {me_m}<button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span></button>
</div></header>
<div class="scrim"></div>
<nav class="drawer" aria-label="Mobile">
  <div class="d-head"><img src="/assets/img/logo.png" alt="Ibom Air"><button class="d-close" aria-label="Close menu">×</button></div>
  {drawer_html()}
  <div class="d-cta"><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">{d_auth}</div><a class="btn btn-primary" href="/book">Book a flight</a><a class="btn btn-line" href="/manage-booking">Manage booking</a><a class="btn btn-line" href="/check-in">Check in</a><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><button class="btn btn-line" data-search-open>{ic("search")} Search</button><button class="btn btn-line" data-lang-open aria-haspopup="dialog">{ic("globe")} <span data-lang-label>NG · EN</span></button></div></div>
</nav>'''

SOCIAL_URL={'Facebook':'https://facebook.com/ibomairlines','X':'https://x.com/ibomairlines','Instagram':'https://instagram.com/ibomairlines','YouTube':'https://www.youtube.com/channel/UCPx29ixJJ4oxwrggBiXQboQ','LinkedIn':'https://www.linkedin.com/company/ibomairlines','TikTok':'https://www.tiktok.com/@ibomairlines'}

def footer():
    cols = [
      ('Book & manage',[('Book a flight','/book'),('Manage booking','/manage-booking'),('Online check-in','/check-in'),('Flight status','/flight-status'),('Destinations','/destinations')]),
      ('Travel information',[('Baggage','/travel-information/baggage'),('On board','/travel-information/on-board'),('Restricted items','/travel-information/restricted-items'),('Special assistance','/travel-information/assistance'),('FAQs','/faqs')]),
      ('Policies',[('Refund policy','/travel-information/refund-policy'),('Ticket change policy','/travel-information/ticket-change-policy'),('No-show policy','/travel-information/no-show-policy'),('Conditions of carriage','/travel-information/conditions-of-carriage'),('GDS policy','/travel-information/gds-policy'),('ADM policy','/travel-information/adm-policy')]),
      ('Ibom Air',[('Corporate profile','/about'),('On-time performance','/about/on-time-performance'),('Blog','/blog'),('News','/about/news'),('Careers','/about/careers'),('Ibom Flyer','/ibom-flyer'),('Contact us','/contact'),('Feedback','/feedback')]),
    ]
    c = ''.join(f'<div><h4>{h}</h4><ul>{"".join(f"<li><a href={chr(34)}{u}{chr(34)}>{t}</a></li>" for t,u in ls)}</ul></div>' for h,ls in cols)
    so = ''.join(f'<a href="{SOCIAL_URL[k]}" target="_blank" rel="noopener" aria-label="Ibom Air on {k}"><svg viewBox="0 0 24 24">{v}</svg></a>' for k,v in SOCIAL.items())
    return f'''<footer class="site-footer"><div class="wrap">
  <div class="foot-top"><div><img class="lg" src="/assets/img/logo-light.png" alt="Ibom Air"><p>Akwa Ibom's own airline, flying across Nigeria and on to Accra since 2019, with the warmth you'd expect from home.</p></div><div class="foot-cols">{c}</div></div>
  <div class="foot-mid"><div class="contact"><div><b>Reservations</b><span>reservations@ibomair.com</span></div><div><b>Customer service</b><span>+234 700 123 594 266 · 7am to 5pm WAT</span></div><div><b>Head office</b><span>Victor Attah Int'l Airport, Uyo</span></div></div><img class="iosa" data-src="iosa" alt="IOSA registered operator · IATA member"></div>
  <div class="foot-bottom"><span class="foot-legal">Independent redesign by Ifedubem Ezike · not affiliated with Ibom Air · logo and photography © Ibom Air · <span data-curyear>2026</span></span><div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap"><button class="lite-btn" data-lite aria-pressed="false">Data saver: Off</button><div class="socials">{so}</div></div></div>
</div></footer>
<div class="toast" id="toast"><span>Demo only.</span></div>'''

import hashlib
def ver(url):
    """Cache-busting: append a short hash of the file's contents, so every change gets a new URL."""
    try:
        with open(os.path.join(ROOT, url.lstrip('/')),'rb') as fh: h=hashlib.md5(fh.read()).hexdigest()[:8]
        return f'{url}?v={h}'
    except OSError:
        return url

def page(path, title, body, cur='', desc='', scripts=(), css=(), flow='', bodycls='', shell='', nav_right=None):
    css_links = ''.join(f'<link rel="stylesheet" href="{ver(c)}">' for c in ('/assets/css/site.css',)+tuple(css))
    js = ''.join(f'<script src="{ver(s)}" defer></script>' for s in ('/assets/js/i18n.js','/assets/js/site.js','/assets/js/search.js','/assets/js/features.js')+tuple(scripts))
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Ibom Air</title>
<meta name="description" content="{desc or 'Book flights across Nigeria and to Accra with Ibom Air.'}">
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/img/logo.png">
{FONTS}
{css_links}
</head>
<body{f' data-flow="{flow}"' if flow else ''}{f' class="{bodycls}"' if bodycls else ''}>
{header(cur, nav_right) if shell!='auth' else ''}
<main id="main">
{body}
</main>
{footer() if not shell else '<div class="toast" id="toast"><span>Done.</span></div>'}
{js}
</body>
</html>'''
    out = os.path.join(ROOT, path.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w') as f:
        f.write(html)
    return path

def cine_bg(img):
    """Full-bleed 'video' of a still: slow camera drift, light sweep, grain and overlay."""
    return f'<div class="cine-bg" aria-hidden="true"><div class="cine-cam">{ph(img)}</div><div class="cine-light"></div><div class="cine-grain"></div><div class="cine-shade"></div></div>'

def page_hero(title, lead='', crumbs=(), img=None, kicker='', actions=''):
    cr = '<a href="/">Home</a>' + ''.join(f'<span><a href="{u}">{t}</a></span>' if u else f'<span>{t}</span>' for t,u in crumbs)
    k = f'<span class="kicker{" light" if img else ""}"><i></i>{kicker}</span>' if kicker else ''
    if img:
        return f'''<section class="page-hero cine">{cine_bg(img)}<div class="wrap"><div class="cine-copy"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>{k}<h1 class="display h1" style="margin-top:14px">{title}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}{actions}</div></div></section>'''
    return f'''<section class="page-hero"><div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>{k}<h1 class="display h1" style="margin-top:14px">{title}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}{actions}</div></div></section>'''

def booking_widget(cls='', notch='var(--paper)'):
    return f'''<div class="pass bw {cls}" style="--notch:{notch}">
  <div class="pass-main">
    <div class="bw-tabs" role="tablist">
      <button class="bw-tab" role="tab" aria-selected="true" data-tab="book">{ic("plane")}Book a flight</button>
      <button class="bw-tab" role="tab" aria-selected="false" data-tab="manage">{ic("doc")}Manage booking</button>
      <button class="bw-tab" role="tab" aria-selected="false" data-tab="checkin">{ic("check")}Check in</button>
      <button class="bw-tab" role="tab" aria-selected="false" data-tab="status">{ic("clock")}Flight status</button>
    </div>
    <form class="bw-panel" data-panel="book" id="flightSearch">
      <div class="trip"><label><input type="radio" name="trip" value="rt" checked> Return</label><label><input type="radio" name="trip" value="ow"> One way</label><label><input type="radio" name="trip" value="mc"> Multi-city</label></div>
      <div class="fields">
        <div class="fld od"><div class="fld"><label for="bw-from">From</label><select id="bw-from" name="from" data-cities="QUO"></select></div><button type="button" class="swap" aria-label="Swap cities">{ic("swap")}</button><div class="fld"><label for="bw-to">To</label><select id="bw-to" name="to" data-cities="LOS"></select></div></div>
        <div class="fld"><label for="bw-dep">Depart</label><input type="date" id="bw-dep" name="dep" data-in="7"></div>
        <div class="fld"><label for="bw-ret">Return</label><input type="date" id="bw-ret" name="ret" data-in="14"></div>
        <div class="fld pax-fld"><span class="lbl" id="paxLbl">Travellers · Cabin</span><button type="button" class="pax-btn" aria-haspopup="dialog" aria-expanded="false" aria-describedby="paxLbl"><span data-pax-sum>1 adult · Economy</span>{ic("chev")}</button>
          <input type="hidden" name="adt" value="1"><input type="hidden" name="chd" value="0"><input type="hidden" name="inf" value="0"><input type="hidden" name="cabin" value="Y">
          <div class="pax-pop" role="dialog" aria-label="Travellers and cabin" hidden>
            <div class="pax-row"><div><b>Adults</b><span>12 years and over</span></div><div class="stepper"><button type="button" data-k="adt" data-d="-1" aria-label="Fewer adults">−</button><output data-o="adt">1</output><button type="button" data-k="adt" data-d="1" aria-label="More adults">+</button></div></div>
            <div class="pax-row"><div><b>Children</b><span>2 to 11 years</span></div><div class="stepper"><button type="button" data-k="chd" data-d="-1" aria-label="Fewer children">−</button><output data-o="chd">0</output><button type="button" data-k="chd" data-d="1" aria-label="More children">+</button></div></div>
            <div class="pax-row"><div><b>Infants</b><span>Under 2, on an adult’s lap</span></div><div class="stepper"><button type="button" data-k="inf" data-d="-1" aria-label="Fewer infants">−</button><output data-o="inf">0</output><button type="button" data-k="inf" data-d="1" aria-label="More infants">+</button></div></div>
            <div class="seg-cabin"><button type="button" class="on" data-cab="Y">Economy</button><button type="button" data-cab="W">Premium Economy</button></div>
            <p class="note" style="margin:10px 0 0">Up to 9 travellers. One infant per adult.</p>
            <button type="button" class="btn btn-green btn-block btn-sm pax-done" style="margin-top:12px">Done</button>
          </div></div>
      </div>
      <div class="bw-foot"><label class="chk"><input type="checkbox" name="stars" value="1"> Pay with Ibom Flyer gold stars</label><button type="button" class="textlink" data-promo-open aria-expanded="false">+ Promo code</button></div>
      <div class="mc-note" hidden>Multi-city: search each flight as a one-way trip. Fares are the same, and you can keep every trip in one Ibom Flyer account.</div>
      <div class="promo-row" hidden><input name="promo" placeholder="Promo code" aria-label="Promo code" maxlength="14" autocomplete="off"><button type="button" class="btn btn-line btn-sm" data-promo-apply>Apply</button><span class="promo-msg" role="status"></span></div>
    </form>
    <form class="bw-panel" data-panel="manage" id="manageForm" hidden>
      <div class="alt-fields"><div class="fld"><label>Booking reference</label><input placeholder="e.g. 6XK2PQ" maxlength="6"></div><div class="fld"><label>Last name</label><input placeholder="As on your booking"></div></div>
      <p class="note">Change flights up to 4 hours before departure, choose seats or add bags.</p>
    </form>
    <form class="bw-panel" data-panel="checkin" id="checkinForm" hidden>
      <div class="alt-fields"><div class="fld"><label>Booking reference or ticket number</label><input placeholder="e.g. 6XK2PQ"></div><div class="fld"><label>Last name</label><input placeholder="As on your booking"></div></div>
      <p class="note">Online check-in opens 24 hours before departure.</p>
    </form>
    <form class="bw-panel" data-panel="status" id="statusForm" hidden>
      <div class="alt-fields"><div class="fld"><label>From</label><select name="from" data-cities="QUO"></select></div><div class="fld"><label>To</label><select name="to"><option value="">All destinations</option><option value="LOS">Lagos (LOS)</option><option value="ABV">Abuja (ABV)</option><option value="ACC">Accra (ACC)</option><option value="CBQ">Calabar (CBQ)</option><option value="ENU">Enugu (ENU)</option><option value="PHC">Port Harcourt (PHC)</option><option value="QUO">Uyo (QUO)</option></select></div></div>
      <p class="note">Live status for today's flights.</p>
    </form>
  </div>
  <div class="pass-stub">
    <div class="code"><div><small>Boarding with</small><b>Ibom Air</b></div></div>
    <div class="barcode"></div>
    <button class="btn btn-primary btn-block" type="submit" form="flightSearch" id="bwGo">Search flights <span class="arr">→</span></button>
  </div>
</div>
<script>document.addEventListener('DOMContentLoaded',()=>{{const go=document.getElementById('bwGo');document.querySelectorAll('.bw-tab').forEach(t=>t.addEventListener('click',()=>{{const m={{book:['flightSearch','Search flights'],manage:['manageForm','Find booking'],checkin:['checkinForm','Check in'],status:['statusForm','Check status']}}[t.dataset.tab];go.setAttribute('form',m[0]);go.innerHTML=m[1]+' <span class="arr">→</span>'}}))}})</script>'''
