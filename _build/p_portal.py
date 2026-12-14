"""Ibom Flyer: log in, create account and the member app, in their own app shell."""
from tpl import *

CSS = ('/assets/css/portal.css',)
JS = ('/assets/js/portal.js',)

EYE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7S1 12 1 12z"/><circle cx="12" cy="12" r="3"/>'
       '<path class="slash" d="M3 3l18 18"/></svg>')

# Line icons (stroke) for the app, separate from the site's filled set
L = {
 'home':'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h5v-6h4v6h5V10"/>',
 'trips':'<path d="M2 16l20-6-4-3-6 2-5-4-2 1 3 5-4 1-2-2-1 1z"/><path d="M3 21h18"/>',
 'stars':'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 'gift':'<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18"/><path d="M12 8C10 4 6 4 6 6.5S9 8 12 8zM12 8c2-4 6-4 6-1.5S15 8 12 8z"/>',
 'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.5-7 8-7s7 2.5 8 7"/>',
 'bell':'<path d="M6 16V11a6 6 0 0112 0v5l2 2H4z"/><path d="M10 21h4"/>',
 'help':'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 015 0c0 1.7-2.5 2-2.5 4"/><path d="M12 17h.01"/>',
 'out':'<path d="M15 4h4v16h-4"/><path d="M10 8l-4 4 4 4M6 12h11"/>',
 'book':'<path d="M2 16l20-6-4-3-6 2-5-4-2 1 3 5-4 1-2-2-1 1z"/>',
 'check':'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 12l3 3 5-6"/>',
 'manage':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M8 15h4"/>',
 'status':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'x':'<path d="M6 6l12 12M18 6L6 18"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'back':'<path d="M19 12H5M11 6l-6 6 6 6"/>',
 'shield':'<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'plane':'<path d="M21 15.5l-8-5V4.5a1.5 1.5 0 00-3 0v6l-8 5v2l8-2.5v4.5l-2 1.5V22l3.5-1 3.5 1v-1.5l-2-1.5V15l8 2.5z"/>',
 'seat':'<path d="M7 4v9h10"/><path d="M7 13l-1 7M17 13v7M5 9h4"/>',
 'bag':'<rect x="5" y="7" width="14" height="13" rx="2"/><path d="M9 7V4h6v3M9 20v1M15 20v1"/>',
 'phone':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'chev':'<path d="M9 6l6 6-6 6"/>',
}
def li(n, cls=''):
    return f'<svg class="li {cls}" viewBox="0 0 24 24" aria-hidden="true">{L[n]}</svg>'

def topbar(kind, right=''):
    return f'''<header class="pf-top {kind}"><div class="pf-top-in">
  <a href="/" class="pf-brand" aria-label="Ibom Air home"><img src="/assets/img/logo.png" alt="Ibom Air" width="104" height="34"><span>Ibom Flyer</span></a>
  <div class="pf-top-r">{right}</div>
</div></header>'''

SECLINE = f'<p class="au-sec">{li("lock")}<span>Sample sign-in. Fields hold demo details and won\'t accept a real password.</span></p>'
LEGAL = '<p class="pf-legal">Independent redesign by Ifedubem Ezike · not affiliated with Ibom Air</p>'

def pw_field(id_, label):
    return f'''<div class="au-fld au-pw"><label for="{id_}">{label}</label><input id="{id_}" type="password" value="samplepassword" readonly autocomplete="off">
<button type="button" class="au-eye" data-eye="{id_}" aria-label="Show password" aria-pressed="false">{EYE}</button></div>'''

def fld(id_, label, value, half=False):
    return f'<div class="au-fld{" half" if half else ""}"><label for="{id_}">{label}</label><input id="{id_}" value="{value}" readonly></div>'

def auth_shell(img, inner, switch):
    return f'''{topbar('is-auth', '<a class="pf-ghost" href="/">'+li('back')+'<span>Back to ibomair</span></a>')}
<section class="au">
  {ph(img,'au-bg')}<div class="au-shade"></div>
  <div class="au-wrap">
    <div class="au-pitch">
      <span class="au-kick">Ibom Flyer</span>
      <h2>Every flight <em>counts.</em></h2>
      <p>Earn gold stars on every trip, spend them on flights and upgrades, and keep your bookings in one place.</p>
      <div class="au-stats"><div><b>7</b><span>cities</span></div><div><b>3</b><span>member tiers</span></div><div><b>1</b><span>account</span></div></div>
    </div>
    <div class="au-card">
      <nav class="au-switch" aria-label="Account">{switch}</nav>
      {inner}
    </div>
  </div>
  {LEGAL}
</section>'''

def build_auth():
    sw_login = '<a href="/account/login" class="on" aria-current="page">Log in</a><a href="/account/create">Create account</a>'
    sw_create = '<a href="/account/login">Log in</a><a href="/account/create" class="on" aria-current="page">Create account</a>'

    login = f'''<div class="au-head"><h1>Welcome <em>back</em></h1><p>Log in to see your trips and gold stars.</p></div>
{SECLINE}
<div class="au-method" role="tablist" aria-label="Log-in method">
  <button role="tab" aria-selected="true" data-m="pw">Password</button><button role="tab" aria-selected="false" data-m="otp">One-time code</button>
</div>
<form id="auLogin" class="au-form" data-m="pw">
  <div class="m-pw">
    {fld('li-id','Email or Ibom Flyer number','ada.okon@example.com')}
    {pw_field('li-pw','Password')}
    <div class="au-row"><label class="au-chk"><input type="checkbox" checked disabled><span></span>Keep me logged in</label><button type="button" class="au-link" data-forgot>Forgot password?</button></div>
    <div class="au-forgot" hidden>{li('mail')}<span>We'd email a reset link to <b>a••••@example.com</b>. This sample sends nothing.</span></div>
  </div>
  <div class="m-otp" hidden>
    {fld('li-ph','Mobile number','+234 800 000 0000')}
    <div class="otp-sent" hidden><p>Enter the 6-digit code sent to <b>••• 0000</b></p>
      <div class="otp-boxes" aria-label="Sample code">{''.join(f'<input value="{d}" readonly maxlength="1" aria-label="Digit {i+1}">' for i,d in enumerate('482916'))}</div>
      <button type="button" class="au-link" data-resend>Resend code in <span data-count>0:30</span></button></div>
  </div>
  <button class="au-btn" type="submit"><span class="t">Log in</span><span class="spin" aria-hidden="true"></span>{li('arrow')}</button>
</form>
<p class="au-foot">New to Ibom Flyer? <a href="/account/create">Join free</a></p>'''
    page('/account/login.html', 'Log in', auth_shell('fleet', login, sw_login), css=CSS, scripts=JS, bodycls='pf auth-pg', shell='auth', flow='login')

    create = f'''<div class="au-make">
<div class="au-head"><h1>Join <em>Ibom Flyer</em></h1><p>It's free and takes about a minute.</p></div>
{SECLINE}
<form id="auCreate" class="au-form">
  <p class="au-sec-h">About you</p>
  <div class="au-grid">{fld('ca-t','Title','Ms',True)}{fld('ca-n','Nationality','Nigerian',True)}{fld('ca-f','First name','Ada',True)}{fld('ca-l','Last name','Okon',True)}</div>
  <p class="au-hint">Use your name exactly as it appears on your ID or passport.</p>
  <p class="au-sec-h">Contact</p>
  <div class="au-grid">{fld('ca-e','Email','ada.okon@example.com',True)}{fld('ca-m','Mobile','+234 800 000 0000',True)}</div>
  <p class="au-sec-h">Security</p>
  {pw_field('ca-p','Create a password')}
  <div class="au-meter" aria-label="Password strength: strong"><i></i><i></i><i></i><i></i><span>Strong</span></div>
  <label class="au-chk"><input type="checkbox" checked disabled><span></span>Send me fares and member offers</label>
  <label class="au-chk"><input type="checkbox" checked disabled><span></span>I accept the <a href="/ibom-flyer/terms">Ibom Flyer terms</a></label>
  <button class="au-btn" type="submit"><span class="t">Create my account</span><span class="spin" aria-hidden="true"></span>{li('arrow')}</button>
</form>
<p class="au-foot">Already a member? <a href="/account/login">Log in</a></p>
</div>
<div class="au-done" hidden>
  <div class="au-done-card"><div class="mc mc-green"><img src="/assets/img/logo-light.png" alt=""><div class="mc-num">QI 0042 7719</div><div class="mc-row"><div>Member<b>Ada Okon</b></div><div>Tier<b>Green Flyer</b></div></div></div></div>
  <h1>Welcome aboard, <em>Ada</em></h1>
  <p>Your Ibom Flyer number is <b>QI 0042 7719</b>. Add it to every booking to collect gold stars.</p>
  <a class="au-btn" href="/ibom-flyer/account"><span class="t">Go to my account</span>{li('arrow')}</a>
</div>'''
    page('/account/create.html', 'Create an account', auth_shell('onboard', create, sw_create), css=CSS, scripts=JS, bodycls='pf auth-pg', shell='auth', flow='create')


# ------------------------------------------------------------------ member app
ACTS = [('5 Dec 2026','QUO → LOS','QI 0312 · Economy Flex',1850,'earn'),('28 Nov 2026','LOS → QUO','QI 0315 · Economy Flex',1850,'earn'),
        ('14 Nov 2026','Date change','Booking K7QX2M',-3000,'spend'),('2 Nov 2026','QUO → ABV','QI 0322 · Premium Economy',2100,'earn'),
        ('19 Oct 2026','Patronage bonus','10th flight this year',1000,'earn'),('30 Sep 2026','ABV → QUO','QI 0323 · Economy Discount',1400,'earn'),
        ('12 Sep 2026','Cabin upgrade','QUO → ACC',-10000,'spend'),('12 Sep 2026','QUO → ACC','QI 0360 · Economy Flex',2600,'earn'),
        ('14 Aug 2026','QUO → CBQ','QI 0380 · Economy Discount',900,'earn')]
MONTHS = [('Jan',1400),('Feb',1850),('Mar',900),('Apr',2100),('May',1850),('Jun',2150),('Jul',2600),('Aug',900),('Sep',4000),('Oct',1000),('Nov',3950),('Dec',1850)]

CITY={'QUO':'uyo','LOS':'lagos','ABV':'abuja','ACC':'accra','CBQ':'calabar','PHC':'port harcourt','ENU':'enugu'}
def act_row(d,t,s,v,k):
    q=(t+' '+s+' '+d+' '+' '.join(n for c,n in CITY.items() if c in t+s)).lower()
    sign = '+' if v>0 else '−'
    return f'<li class="ac-row" data-k="{k}" data-q="{q}"><span class="ac-ic {k}">{li("plane" if "→" in t else ("stars" if k=="earn" else "gift"))}</span><div><b>{t}</b><small>{s} · {d}</small></div><span class="ac-v {k}">{sign}{abs(v):,}</span></li>'

def mcard(cls='mc-green', tier='Green Flyer'):
    return f'<div class="mc {cls}"><img src="/assets/img/logo-light.png" alt=""><div class="mc-num">QI 0042 7719</div><div class="mc-row"><div>Member<b>Ada Okon</b></div><div>Tier<b>{tier}</b></div></div></div>'

TRIPS = [
 dict(id='t1',img='lagos',a='QUO',ac='Uyo',b='LOS',bc='Lagos',date='Sat 19 Dec 2026',dep='07:15',arr='08:20',no='QI 0312',fare='Economy Flex',seat='4A',ref='K7QX2M',up=True),
 dict(id='t2',img='uyo',a='LOS',ac='Lagos',b='QUO',bc='Uyo',date='Mon 4 Jan 2027',dep='17:45',arr='18:50',no='QI 0315',fare='Economy Flex',seat='4A',ref='K7QX2M',up=True),
 dict(id='t3',img='abuja',a='QUO',ac='Uyo',b='ABV',bc='Abuja',date='Mon 2 Nov 2026',dep='09:30',arr='10:45',no='QI 0322',fare='Premium Economy',seat='2C',ref='P4LM8R',up=False,earned=2100),
 dict(id='t4',img='accra',a='QUO',ac='Uyo',b='ACC',bc='Accra',date='Sat 12 Sep 2026',dep='11:10',arr='12:05',no='QI 0360',fare='Premium Economy (upgrade)',seat='1A',ref='W2HN5T',up=False,earned=2600),
 dict(id='t5',img='calabar',a='QUO',ac='Uyo',b='CBQ',bc='Calabar',date='Fri 14 Aug 2026',dep='14:00',arr='14:35',no='QI 0380',fare='Economy Discount',seat='9D',ref='C8VQ1J',up=False,earned=900),
]
def trip_card(t):
    tag = f'<span class="tc-tag up">Booking {t["ref"]}</span>' if t['up'] else f'<span class="tc-tag">+{t["earned"]:,} stars</span>'
    return f'''<button class="tc{' past' if not t['up'] else ''}" data-trip="{t['id']}" aria-haspopup="dialog">
  {ph(t['img'],'tc-img')}
  <span class="tc-body"><span class="tc-route"><b>{t['a']}</b><i>{li('plane')}</i><b>{t['b']}</b></span>
  <span class="tc-when">{t['date']} · {t['dep']} → {t['arr']}</span><span class="tc-meta">{t['no']} · {t['fare']}</span>
  <span class="tc-foot">{tag}<span class="tc-more">Details {li('chev')}</span></span></span></button>'''

def trip_sheet(t):
    actions = ('<div class="sh-acts"><button class="pf-btn demo-link" data-msg="Seat changes aren\'t available in this sample.">'+li('seat')+'Change seat</button>'
               '<button class="pf-btn demo-link" data-msg="Adding bags isn\'t available in this sample.">'+li('bag')+'Add a bag</button>'
               '<a class="pf-btn primary" href="/check-in">'+li('check')+'Check in</a></div>') if t['up'] else \
              f'<div class="sh-earned">{li("stars")}<span><b>+{t["earned"]:,} gold stars</b> earned on this flight</span></div>'
    return f'''<template id="sheet-{t['id']}"><div class="sh-hero">{ph(t['img'],'sh-img')}<div class="sh-hero-txt"><span>{t['date']}</span><h2>{t['ac']} to {t['bc']}</h2></div></div>
<div class="sh-body">
  <div class="sh-pass"><div><b>{t['a']}</b><span>{t['ac']}</span><em>{t['dep']}</em></div><div class="sh-line">{li('plane')}<small>Direct</small></div><div style="text-align:right"><b>{t['b']}</b><span>{t['bc']}</span><em>{t['arr']}</em></div></div>
  <dl class="sh-facts"><div><dt>Flight</dt><dd>{t['no']}</dd></div><div><dt>Fare</dt><dd>{t['fare']}</dd></div><div><dt>Seat</dt><dd>{t['seat']}</dd></div><div><dt>Booking</dt><dd>{t['ref']}</dd></div><div><dt>Passenger</dt><dd>Ms Ada Okon</dd></div><div><dt>Bags</dt><dd>1 × 20 kg</dd></div></dl>
  {actions}
</div></template>'''

REWARDS = [('flight','lagos','One-way Economy','Anywhere we fly in Nigeria',18000),('flight','accra','One-way to Accra','Economy, international',24000),
           ('upgrade','onboard','Cabin upgrade','Economy to Premium Economy',10000),('flight','abuja','One-way Premium Economy','Anywhere we fly in Nigeria',28000),
           ('extra','baggage','Extra 10 kg bag','On any domestic flight',3000),('extra','checkin','Free date change','Waive the change fee once',3000)]
BAL = 21400

def build_app():
    nav = [('home','Home','home'),('trips','Trips','trips'),('stars','Gold stars','stars'),('rewards','Rewards','gift'),('profile','Profile','user')]
    rail = ''.join(f'<a href="#{k}" class="rl" data-sec="{k}">{li(i)}<span>{t}</span>{"<em>2</em>" if k=="trips" else ""}</a>' for k,t,i in nav)
    tabs = ''.join(f'<a href="#{k}" class="tb" data-sec="{k}">{li(i)}<span>{'Stars' if k=="stars" else t}</span></a>' for k,t,i in nav)
    notes = [('plane','Check-in opens Friday','QUO → LOS on Sat 19 Dec. Check in from 24 hours before.','2h ago',True),
             ('stars','+1,850 gold stars','Your Lagos trip on 5 Dec has been credited.','9 Dec',True),
             ('gift','Accra is within reach','2,600 more stars and you can fly there on points.','1 Dec',False)]
    notes_html = ''.join(f'<li class="nt{" new" if n else ""}"><span class="nt-ic">{li(i)}</span><div><b>{t}</b><p>{d}</p><small>{w}</small></div></li>' for i,t,d,w,n in notes)
    right = f'''<div class="pf-pop"><button class="pf-icon" data-pop="notif" aria-label="Notifications, 2 new" aria-expanded="false">{li('bell')}<i class="dot"></i></button>
  <div class="pop pop-notif" id="pop-notif" hidden><div class="pop-h"><b>Notifications</b><button class="au-link" data-readall>Mark all read</button></div><ul>{notes_html}</ul></div></div>
<div class="pf-pop"><button class="pf-me" data-pop="me" aria-label="Account menu" aria-expanded="false"><span class="av">AO</span><span class="me-t"><b>Ada Okon</b><small><i class="on-dot"></i>Logged in</small></span>{li('chev','rot')}</button>
  <div class="pop pop-me" id="pop-me" hidden><div class="pop-who"><span class="av">AO</span><div><b>Ada Okon</b><small><i class="on-dot"></i>Logged in · QI 0042 7719</small></div></div><hr><a href="#profile">{li('user')}Profile</a><a href="#profile" data-ptab="prefs">{li('bell')}Preferences</a><a href="/faqs">{li('help')}Help</a><hr><a href="/account/login" data-signout>{li('out')}Sign out</a></div></div>'''

    acts = ''.join(act_row(*a) for a in ACTS)
    mx = max(v for _,v in MONTHS)
    bars = ''.join(f'<div class="bar"><span class="bv">{v:,}</span><i style="--h:{v/mx*100:.1f}%"></i><span class="bm">{m}</span></div>' for m,v in MONTHS)
    rw = ''.join(f'''<article class="rw" data-cat="{c}">{ph(img,'rw-img')}<div class="rw-b"><span class="rw-cat">{ {'flight':'Flight','upgrade':'Upgrade','extra':'Extra'}[c] }</span><b>{t}</b><p>{s}</p>
<div class="rw-f"><span class="rw-cost">{li('stars')}<b>{n:,}</b></span>{f'<button class="pf-btn primary sm" data-redeem="{t}" data-cost="{n}">Redeem</button>' if n<=BAL else f'<span class="rw-need"><i style="--p:{BAL/n*100:.0f}%"></i>{n-BAL:,} to go</span>'}</div></div></article>''' for c,img,t,s,n in REWARDS)
    def tog(id_, t, s, on=True):
        return f'<label class="tg"><span><b>{t}</b><small>{s}</small></span><input type="checkbox" id="{id_}"{" checked" if on else ""}><i aria-hidden="true"></i></label>'
    def row(k, v, act=''):
        return f'<div class="pr-row"><span>{k}</span><b>{v}</b>{act}</div>'

    body = f'''<div class="pf-app">
<aside class="pf-rail" aria-label="Ibom Flyer">
  <nav>{rail}</nav>
  <div class="rl-foot"><a href="/faqs" class="rl">{li('help')}<span>Help</span></a><a href="/account/login" class="rl" data-signout>{li('out')}<span>Sign out</span></a>{LEGAL}</div>
</aside>
<div class="pf-main">

<section class="sec" id="sec-home" data-sec="home">
  <div class="hero-card">
    {ph('clouds','hero-bg')}
    <div class="hero-l"><span class="hc-kick" id="pfGreet">Welcome back</span><h1>Ada <em>Okon</em></h1>
      <div class="hc-bal"><span>Gold stars</span><b class="tnum" data-count="21400">21,400</b></div>
      <div class="hc-tier"><div class="hc-tier-t"><span><i class="tdot g"></i>Green Flyer</span><span><b>5,750</b> to Orange</span></div><div class="hc-prog"><i style="--w:77%"></i></div><small>19,250 of 25,000 tier stars this year</small></div>
    </div>
    <div class="hero-r"><button class="flip" aria-label="Flip membership card" aria-pressed="false"><span class="flip-in">
      <span class="flip-f">{mcard()}</span>
      <span class="flip-b"><span class="mc mc-back"><span class="mc-bar" aria-hidden="true">{''.join('<i></i>' for _ in range(34))}</span><span class="mc-num">QI 0042 7719</span><small>Show at check-in and boarding</small></span></span>
    </span></button><small class="flip-hint">Tap the card to flip</small></div>
  </div>

  <div class="quick">
    <a href="/book">{li('book')}<b>Book a flight</b><small>Earn on every fare</small></a>
    <a href="/check-in">{li('check')}<b>Check in</b><small>From 24h before</small></a>
    <a href="/manage-booking">{li('manage')}<b>Manage booking</b><small>Seats, bags, dates</small></a>
    <a href="/flight-status">{li('status')}<b>Flight status</b><small>Live times</small></a>
  </div>

  <div class="g2">
    <article class="card next">
      <div class="card-h"><h2>Next trip</h2><span class="pill ok" id="pfDeparts">Upcoming</span></div>
      <button class="np" data-trip="t1" aria-haspopup="dialog">
        {ph('lagos','np-img')}
        <span class="np-b"><span class="np-route"><span><b>QUO</b><small>Uyo</small></span><span class="np-line">{li('plane')}<small>1h 05m</small></span><span class="r"><b>LOS</b><small>Lagos</small></span></span>
        <span class="np-facts"><span><small>Date</small><b>Sat 19 Dec</b></span><span><small>Departs</small><b>07:15</b></span><span><small>Flight</small><b>QI 0312</b></span><span><small>Seat</small><b>4A</b></span></span></span>
      </button>
    </article>
    <article class="card">
      <div class="card-h"><h2>Recent activity</h2><a href="#stars" class="lnk">See all {li('chev')}</a></div>
      <ul class="ac">{''.join(act_row(*a) for a in ACTS[:4])}</ul>
    </article>
  </div>

  <div class="offer">{ph('accra','offer-img')}<div class="offer-b"><span class="pill">Within reach</span><h3>Fly to <em>Accra</em> on stars</h3><p>You're 2,600 gold stars away: about one return trip between Uyo and Lagos.</p><a href="#rewards" class="pf-btn primary">See rewards {li('arrow')}</a></div></div>
</section>

<section class="sec" id="sec-trips" data-sec="trips" hidden>
  <div class="sec-h"><div><h1>Your <em>trips</em></h1><p>Tap a trip for the full itinerary.</p></div><a class="pf-btn" href="/manage-booking">{li('manage')}Add a booking</a></div>
  <div class="seg" role="tablist" aria-label="Trips"><button role="tab" aria-selected="true" data-tf="up">Upcoming <em>2</em></button><button role="tab" aria-selected="false" data-tf="past">Past <em>3</em></button></div>
  <div class="tcs" data-tl="up">{''.join(trip_card(t) for t in TRIPS if t['up'])}</div>
  <div class="tcs" data-tl="past" hidden>{''.join(trip_card(t) for t in TRIPS if not t['up'])}</div>
  <p class="muted sm">Missing stars from a flight? <button class="au-link demo-link" data-msg="Claims open 14 days after you fly. This sample doesn't send claims.">Claim them</button> within 6 months.</p>
</section>

<section class="sec" id="sec-stars" data-sec="stars" hidden>
  <div class="sec-h"><div><h1>Gold <em>stars</em></h1><p>What you've earned and spent in 2026.</p></div></div>
  <div class="kp3"><div class="kp"><span>Balance</span><b class="tnum">21,400</b><small>Includes 9,850 carried over from 2025</small></div><div class="kp"><span>Earned</span><b class="tnum up">+24,550</b><small>From 11 flights and 1 bonus</small></div><div class="kp"><span>Spent</span><b class="tnum dn">−13,000</b><small>1 upgrade, 1 date change</small></div></div>
  <div class="kp-warn">{li('cal')}<span><b>1,200 stars expire on 31 Mar 2027.</b> Fly or redeem before then to keep them.</span></div>
  <article class="card"><div class="card-h"><h2>Earned by month</h2><span class="muted sm">2026</span></div><div class="bars">{bars}</div></article>
  <article class="card"><div class="card-h"><h2>Statement</h2>
    <div class="st-tools"><label class="srch">{li('search')}<input type="search" placeholder="Search activity" aria-label="Search activity" id="stQ"></label>
    <div class="chips" role="group" aria-label="Filter"><button class="on" data-sf="all">All</button><button data-sf="earn">Earned</button><button data-sf="spend">Spent</button></div></div></div>
    <ul class="ac" id="stList">{acts}</ul><p class="ac-empty" hidden>No activity matches that.</p>
  </article>
</section>

<section class="sec" id="sec-rewards" data-sec="rewards" hidden>
  <div class="sec-h"><div><h1>Spend your <em>stars</em></h1><p>You have <b>21,400</b> gold stars to spend.</p></div></div>
  <div class="chips" role="group" aria-label="Reward type" id="rwF"><button class="on" data-rf="all">All</button><button data-rf="flight">Flights</button><button data-rf="upgrade">Upgrades</button><button data-rf="extra">Extras</button></div>
  <div class="rws">{rw}</div>
  <p class="muted sm">Taxes and charges are paid separately. Star prices here are samples; the <a href="/ibom-flyer">Ibom Flyer page</a> has the published tables.</p>
</section>

<section class="sec" id="sec-profile" data-sec="profile" hidden>
  <div class="pr-top"><span class="av lg">AO</span><div><h1>Ada <em>Okon</em></h1><p>QI 0042 7719 · Green Flyer · Member since March 2021</p></div></div>
  <div class="seg" role="tablist" aria-label="Profile"><button role="tab" aria-selected="true" data-pt="details">Details</button><button role="tab" aria-selected="false" data-pt="prefs">Preferences</button><button role="tab" aria-selected="false" data-pt="security">Security</button></div>
  <div class="pt" data-pp="details"><div class="g2">
    <article class="card"><div class="card-h"><h2>Personal</h2><button class="lnk demo-link" data-msg="This sample profile can't be edited.">Edit</button></div>{row('Name','Ms Ada Okon')}{row('Email','a••••@example.com')}{row('Mobile','+234 ••• ••• 0000')}{row('Nationality','Nigerian')}</article>
    <article class="card"><div class="card-h"><h2>Travel</h2><button class="lnk demo-link" data-msg="This sample profile can't be edited.">Edit</button></div>{row('Home airport','Uyo (QUO)')}{row('Seat','Window, front of cabin')}{row('Meal','No preference')}{row('Assistance','None')}</article>
  </div></div>
  <div class="pt" data-pp="prefs" hidden><div class="g2">
    <article class="card"><div class="card-h"><h2>Trip updates</h2></div>{tog('pWa','WhatsApp','Gate changes, delays and boarding passes')}{tog('pSms','SMS','For when data is patchy')}{tog('pMail','Email','Receipts and itineraries')}</article>
    <article class="card"><div class="card-h"><h2>Offers &amp; app</h2></div>{tog('pOff','Member offers','Fare sales and bonus-star promotions',False)}{tog('pNews','Fulcrum magazine','A monthly round-up',False)}{tog('pLite','Data saver','Lighter photos and less motion',False)}</article>
  </div></div>
  <div class="pt" data-pp="security" hidden><div class="g2">
    <article class="card"><div class="card-h"><h2>Sign-in</h2></div>{row('Password','Changed 3 months ago','<button class="lnk demo-link" data-msg="Password changes aren\'t available in this sample.">Change</button>')}{tog('p2s','Two-step verification','A code by SMS when you log in on a new device')}</article>
    <article class="card"><div class="card-h"><h2>Devices</h2></div>{row('This browser','Active now')}{row('Android phone','Last seen 2 days ago')}<button class="pf-btn demo-link" style="margin-top:14px" data-msg="Signed out of other devices (sample).">{li('out')}Sign out of other devices</button></article>
  </div></div>
</section>

</div></div>

<nav class="pf-tabs" aria-label="Ibom Flyer">{tabs}</nav>

<div class="sheet" id="sheet" hidden><div class="sheet-scrim" data-close></div><div class="sheet-p" role="dialog" aria-modal="true" aria-label="Trip details"><button class="sheet-x" data-close aria-label="Close">{li('x')}</button><div class="sheet-c"></div></div></div>
<div class="modal" id="redeem" hidden><div class="sheet-scrim" data-mclose></div><div class="modal-p" role="dialog" aria-modal="true" aria-labelledby="rdT">
  <div class="rd-ask"><span class="rd-ic">{li('gift')}</span><h2 id="rdT">Redeem <span data-rt></span>?</h2><p>This uses <b data-rc></b> of your 21,400 gold stars. You'd pick dates next.</p><div class="rd-b"><button class="pf-btn" data-mclose>Not now</button><button class="pf-btn primary" data-confirm>Redeem</button></div></div>
  <div class="rd-ok" hidden><span class="rd-ic ok">{li('check')}</span><h2>Nice choice</h2><p>In a live account you'd choose dates next. This sample doesn't book anything or spend your stars.</p><div class="rd-b"><button class="pf-btn primary" data-mclose>Done</button></div></div>
</div></div>
{''.join(trip_sheet(t) for t in TRIPS)}'''
    page('/ibom-flyer/account.html', 'My Ibom Flyer', body, css=CSS, scripts=JS, cur='flyer', bodycls='pf app-pg', shell='app', flow='app', nav_right=right)

def build():
    build_auth()
    build_app()
