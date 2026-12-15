from tpl import *
from p_blog import corner_html


STORY = [
 # code, slug, chapter, year label, caption, story
 ('UYO','uyo','Chapter I · Born in Uyo','2019','Wings over Akwa Ibom',"Ibom Air received its Air Operator's Certificate in May 2019 and launched services on 7 June 2019 from Victor Attah International Airport."),
 ('LOS','lagos','Chapter II · The business routes','Lagos','Connecting the commercial capital',"The route that matters most to business and family, linking the South-South to Nigeria's commercial heart."),
 ('ABV','abuja','Chapter II · The business routes','Abuja','Straight to the capital',"Government, business and everything in between, a short flight from Uyo."),
 ('PHC','port-harcourt','Chapter III · Closer to home','South-South','Short hops, big difference',"A quick hop to the Garden City and the heart of Nigeria's energy industry."),
 ('ENU','enugu','Chapter III · Closer to home','South-East','The Coal City',"The gateway to the South-East, its universities, markets and rolling hills."),
 ('CBQ','calabar','Chapter III · Closer to home','Cross River','Hill city on the river',"Carnival capital and gateway to the Obudu highlands, minutes from Uyo by air."),
 ('ACC','accra','Chapter IV · Across the Gulf','Accra','Across the Gulf of Guinea',"Accra makes Ibom Air international, and an interline agreement with Etihad Airways opens the world beyond."),
]
def story_cards():
    D={d[0]:d for d in DEST}
    out=[]
    for code,slug,chap,yr,cap,txt in STORY:
        d=D[slug];name,iata,img,airport,tag=d[1],d[2],d[3],d[5],d[6]
        book='' if code=='UYO' else f'<a class="btn btn-primary btn-sm" href="/book/flights?from=QUO&amp;to={iata}">Book a flight</a>'
        out.append(f'''<article class="sm-card" data-k="{code}" data-year="{yr}" data-cap="{cap}" aria-hidden="true">
  <div class="sm-img">{ph(img)}</div>
  <div class="sm-body"><span class="sm-chap">{chap}</span><h3><b>{name}</b><span class="sm-code">{iata}</span></h3><p class="sm-tag">{tag}</p><p>{txt}</p>
  <small class="sm-air">{ic('pin') if 'pin' in I else ''}{airport}</small>
  <div class="sm-acts"><a class="btn btn-line btn-sm" href="/destinations/{slug}">Read more</a>{book}</div></div></article>''')
    out.append('''<article class="sm-card sm-end" data-k="END" data-year="Today" data-cap="7 cities, 1 home" aria-hidden="true"><div class="sm-body"><span class="sm-chap">Today</span><h3><b>7 cities</b><span class="sm-code">1 home</span></h3><p>Six Nigerian cities and Accra, all connected through our home at Uyo.</p><div class="sm-acts"><a class="btn btn-primary btn-sm" href="/destinations">All destinations</a></div></div></article>''')
    return ''.join(out)
def story_chips():
    D={d[0]:d for d in DEST}
    return ''.join(f'<button class="sm-chip" data-k="{c}"><i></i>{D[sl][1]}</button>' for c,sl,*_ in STORY)

def build():
    tickets = ''.join(f'''<a class="ticket rv d{i%3}" href="/destinations/{d[0]}" style="--notch:var(--paper)">
  <div class="media">{ph(d[3])}{'<span class="tag o">International</span>' if d[4]!='Nigeria' else ''}</div>
  <div class="t-body"><div class="route"><span>QUO</span><span class="line"></span><span>{d[2]}</span></div><div class="iata">{d[2]}</div><h3>{d[1]}</h3><p>{d[6]}</p></div></a>''' for i,d in enumerate(DEST) if d[0]!='uyo')

    help_items = [('check','Online check-in','Opens 24 hours before departure','/travel-information/online-check-in'),
                  ('bag','Baggage','Allowances by cabin and route','/travel-information/baggage'),
                  ('seat','On board','Seats, service and safety','/travel-information/on-board'),
                  ('hand','Special assistance','Tell us at least 48 hours ahead','/travel-information/assistance'),
                  ('refund','Refunds & changes','Change up to 4 hours before you fly','/travel-information/ticket-change-policy'),
                  ('ban','Restricted items','What can and can\'t fly with you','/travel-information/restricted-items')]
    help_html = ''.join(f'<a href="{u}" class="rv">{"<span class=ic>"+ic(k)+"</span>"}<div><b>{t}</b><span>{s}</span></div><span class="arr">→</span></a>' for k,t,s,u in help_items)

    body = f'''
<section class="home-hero cinehome" data-scene="0">
  <div class="hh-bgs" aria-hidden="true">{"".join(cine_bg(k).replace('class="cine-bg"', 'class="cine-bg hh-bg'+(" on" if i==0 else "")+'"') for i,k in enumerate(["clouds","accra","fleet","sunset"]))}</div>
  <div class="wrap hh-grid">
    <div class="hh-copy">
      <div class="hh-stack">
        <div class="hh-scene on"><span class="kicker light"><i></i>Akwa Ibom's own airline · since 2019</span><h1 class="display h1">Fly the warmth of <em>Akwa Ibom.</em></h1><p class="lead">Seven cities, one standard of care. From Uyo across Nigeria and on to Accra, on time, every time we can.</p><div class="hh-cta"><a href="#book" class="btn btn-primary">Book a flight <span class="arr">→</span></a><a href="/film" class="btn btn-ghost-w">▶&nbsp; Watch our story</a></div></div>
        <div class="hh-scene"><span class="kicker light"><i></i>International · Ghana</span><h2 class="display h1">Accra is <em>calling.</em></h2><p class="lead">Our first international city, markets, music and the Gulf of Guinea coast, with our own office at Kotoka Terminal 3.</p><div class="hh-cta"><a href="/book/flights?from=QUO&to=ACC" class="btn btn-primary">Find flights to Accra <span class="arr">→</span></a><a href="/blog/first-time-in-accra" class="btn btn-ghost-w">Read the guide</a></div></div>
        <div class="hh-scene"><span class="kicker light"><i></i>IOSA registered · IATA member</span><h2 class="display h1">Safety, <em>audited.</em></h2><p class="lead">A modern fleet of Airbus A220s and Bombardier CRJ900s, flown to world-class standards and independently certified.</p><div class="hh-cta"><a href="/about" class="btn btn-primary">Our standards <span class="arr">→</span></a><a href="/about/on-time-performance" class="btn btn-ghost-w">On-time performance</a></div></div>
        <div class="hh-scene"><span class="kicker light"><i></i>Ibom Flyer</span><h2 class="display h1">Fly more. <em>Be known.</em></h2><p class="lead">Earn gold stars from your very first flight and spend them on tickets, upgrades and date changes.</p><div class="hh-cta"><a href="/account/create" class="btn btn-primary">Create an account <span class="arr">→</span></a><a href="/ibom-flyer" class="btn btn-ghost-w">How it works</a></div></div>
      </div>
      <div class="hh-dots" role="tablist" aria-label="Hero slides">
        <button class="on" role="tab" aria-label="Slide 1: Welcome"></button><button role="tab" aria-label="Slide 2: Accra"></button><button role="tab" aria-label="Slide 3: Safety"></button><button role="tab" aria-label="Slide 4: Ibom Flyer"></button><button type="button" class="hh-pause" aria-label="Pause slideshow"><svg viewBox="0 0 12 12"><rect x="2" y="1" width="3" height="10" rx="1"/><rect x="7" y="1" width="3" height="10" rx="1"/></svg></button>
      </div>
    </div>
  </div>
  <div class="hh-book" id="book"><div class="wrap">{booking_widget()}</div></div>
  <div style="height:24px"></div>
</section>

<section class="block" style="padding-top:60px">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="kicker"><i></i>Where we fly</span><h2 class="h2">Your next <em>boarding pass</em></h2></div>
      <div class="rail-ctrl"><button data-rail="destRail" data-dir="-1" aria-label="Previous">{ic('left')}</button><button data-rail="destRail" data-dir="1" aria-label="Next">{ic('right')}</button></div></div>
    <div class="rail" id="destRail">{tickets}</div>
  </div>
</section>

<section class="block paper" style="padding-top:96px">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="kicker"><i></i>Now boarding</span><h2 class="h2">Stories from <em>the sky</em></h2></div><a class="link" href="/about/news">All news <span class="arr">→</span></a></div>
    <div class="features">
      <a class="feature big rv" href="/destinations/accra">{ph('accra')}<span class="tag w">International</span><h3>Time to explore Accra</h3><p>Markets, music and the Gulf of Guinea coast, with our own customer office at Kotoka Terminal 3.</p><span class="link">Discover Accra <span class="arr">→</span></span></a>
      <a class="feature rv d1" href="/about/news">{ph('news3')}<span class="tag w">Partnership</span><h3>Interline with Etihad Airways</h3><span class="link">Read more <span class="arr">→</span></span></a>
      <a class="feature rv d2" href="/ibom-flyer">{ph('flyer')}<span class="tag w">Ibom Flyer</span><h3>Earn gold stars on every flight</h3><span class="link">Join now <span class="arr">→</span></span></a>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="exp rv">
      <div class="exp-media"><div class="win">{ph('onboard')}</div><div class="badge"><div><b>30kg</b>PREMIUM<br>ALLOWANCE</div></div></div>
      <div>
        <span class="kicker"><i></i>The Ibom Air experience</span>
        <h2 class="h2">Comfort that feels like <em>home.</em></h2>
        <p class="lead">Premium Economy boards first. Seats can be chosen when you book. In Economy, fresh snacks and drinks are on us; in Premium, an enhanced service.</p>
        <div class="specs"><div><b>20 kg</b><span>Economy checked bag (domestic)</span></div><div><b>30 kg</b><span>Premium Economy (domestic)</span></div><div><b>HEPA</b><span>Filtered cabin air</span></div></div>
        <a href="/travel-information/on-board" class="link">See what's on board <span class="arr">→</span></a>
      </div>
    </div>
    <div class="exp flip rv">
      <div class="exp-media"><div class="win">{ph('checkin')}</div></div>
      <div>
        <span class="kicker"><i></i>Before you fly</span>
        <h2 class="h2">The small things, <em>handled.</em></h2>
        <p class="lead">Check in online from 24 hours before departure. For domestic flights, collect your printed boarding pass at the counter before you board.</p>
        <div class="specs"><div><b>24 h</b><span>Online check-in opens</span></div><div><b>4 h</b><span>Last chance to change a flight</span></div><div><b>48 h</b><span>Notice for special assistance</span></div></div>
        <a href="/check-in" class="link">Check in now <span class="arr">→</span></a>
      </div>
    </div>
  </div>
</section>

<section class="block story story-full" id="story">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="kicker light"><i></i>Our story</span><h2 class="h2">From Uyo, <em>with care</em></h2></div><p>How a home-grown airline grew from one city into a network, and kept its welcome intact.</p></div>
  </div>
  <div class="sm-stage" id="storyStage" aria-label="Animated map of the Ibom Air network">
    <svg id="storySvg" viewBox="60 60 1000 600" preserveAspectRatio="xMinYMin meet" aria-hidden="true"></svg>
    <div class="sm-panel"><div class="sm-hud"><b id="mapYear">2019</b><small id="mapCap">Wings over Akwa Ibom</small></div>
    <div class="sm-cards">{story_cards()}</div></div>
    <div class="sm-bar">
      <button class="sm-play" id="smPlay" aria-label="Pause the tour" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><rect class="pz" x="6" y="5" width="4" height="14" rx="1"/><rect class="pz" x="14" y="5" width="4" height="14" rx="1"/><path class="pl" d="M8 5l11 7-11 7z"/></svg></button>
      <div class="sm-chips" role="group" aria-label="Jump to a city">{story_chips()}</div>
    </div>
  </div>
</section>

<section class="block" id="film">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="kicker"><i></i>The film</span><h2 class="h2">Every journey begins with a <em>welcome</em></h2></div><p>A 26-second story, shot on our own fleet and skies.</p></div>
    <div class="film-box rv" id="filmBox"><div class="film-host" id="filmHost"></div>
      <div class="film-ui"><button id="filmPlay" aria-label="Pause"><svg width="18" height="18" viewBox="0 0 18 18" id="filmIcon"><rect x="3" y="2" width="4" height="14" rx="1" fill="#005337"/><rect x="11" y="2" width="4" height="14" rx="1" fill="#005337"/></svg></button><div class="film-bar" id="filmBar"><i id="filmProg"></i></div><a href="/film/ibom-air-concept-film.mp4" download>Download MP4</a></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="flyer-band rv">{ph('flyer')}
      <div><span class="kicker light"><i></i>Ibom Flyer</span><h2 class="h2" style="margin-top:14px">Fly more. <em>Be known.</em></h2><p>Earn gold stars every time you fly, then spend them on tickets, upgrades and date changes. Reach Orange at 25,000 tier stars and Top at 40,000.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><a href="/ibom-flyer" class="btn btn-primary">Explore Ibom Flyer</a><a href="/ibom-flyer/account" class="btn btn-ghost-w">See a sample account</a></div></div>
      <div class="member-card"><img src="/assets/img/logo-light.png" alt=""><div class="num">QI 0042 7719</div><div class="row"><div>Member<b>Ada Okon</b></div><div style="text-align:right">Tier<b>Green Flyer</b></div></div></div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="kicker"><i></i>Help</span><h2 class="h2">Everything for a <em>smooth trip</em></h2></div><a class="btn btn-line btn-sm" href="/faqs">Read the FAQs</a></div>
    <div class="help-list">{help_html}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head rv"><div><span class="kicker"><i></i>The blog corner</span><h2 class="h2">Guides, tips &amp; <em>news</em></h2></div><a class="link" href="/blog">All stories <span class="arr">→</span></a></div>
    {corner_html()}
    <div style="height:80px"></div>
    <div class="signup rv"><h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Fares, routes and stories, <em>first.</em></h2><div><form class="demo" data-ok="You’re on the list. (Sample: your email isn’t stored or sent.)"><input type="email" placeholder="Your email address" aria-label="Email address" required><button class="btn btn-green" type="submit">Subscribe</button></form><small>We'll only send what's worth opening.</small></div></div>
  </div>
</section>'''
    page('/index.html', 'A New Experience', body, cur='', desc='Book flights across Nigeria and to Accra.',
         scripts=('/assets/js/film.js','/assets/js/home.js'), css=('/assets/css/film.css',))
