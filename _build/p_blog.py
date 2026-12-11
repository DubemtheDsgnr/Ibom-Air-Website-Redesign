from tpl import *

OFF = 'https://www.ibomair.com/about/blog/'
POSTS = [
 dict(slug='ibom-air-sustains-profitability', cat='News', date='20 Nov 2026', mins=2, img='news1',
      title='Ibom Air sustains profitability and ratifies two executive director appointments',
      dek='The airline reports a profit of ₦5.485 billion for its latest financial year.',
      body='''<p>Ibom Airlines Limited (Ibom Air) has reported a profit of <strong>₦5.485 billion</strong> for its latest financial year, and has ratified the appointment of two executive directors.</p>
<p>The results continue a run of profitability for the airline, which has built its reputation on schedule reliability, on-time performance and customer service since its launch in June 2019.</p>''', official=True),
 dict(slug='etihad-interline-agreement', cat='News', date='5 Oct 2026', mins=2, img='news3',
      title='Ibom Air signs an interline agreement with Etihad Airways',
      dek='A new partnership that connects Ibom Air customers to the wider world.',
      body='''<p>Ibom Air has signed an interline agreement with <strong>Etihad Airways</strong>, opening onward connections for customers beyond the Ibom Air network.</p>
<p>Travelling on an itinerary that includes a partner airline? Check the partner's own rules — for example its no-show policy — as well as ours.</p>''', official=True),
 dict(slug='board-changes', cat='News', date='12 Oct 2026', mins=1, img='news2',
      title='Board of Ibom Air announces changes to the board',
      dek='An update on the airline\'s board of directors.',
      body='''<p>The Board of Ibom Air has announced changes to its membership. Board profiles are published in the airline's corporate profile.</p>''', official=True),
 dict(slug='48-hours-in-calabar', cat='Guides', date='28 Nov 2026', mins=5, img='calabar',
      title='48 hours in Calabar: the hill city on the river',
      dek='Colonial streets, a museum full of history, and the carnival everyone talks about.',
      body='''<p>Calabar sits high on a hill above the Calabar River, and it rewards slow wandering. A short hop from Uyo, it's an easy weekend.</p>
<h2>Day one: the old town</h2><p>Start in <strong>Duke Town</strong> and <strong>Henshaw Town</strong>, the oldest quarters, where British colonial architecture lines the streets down to the waterfront. Duke Town Church, dating from the 19th century, is widely regarded as one of the oldest churches in Nigeria.</p>
<h2>Day two: the story of the city</h2><p>Give the <strong>National Museum</strong> a morning — it holds original historical documents and artefacts that make sense of everything you saw the day before. Then end on the waterfront as the light drops over the river.</p>
<h2>When to go</h2><p>Calabar is one of Nigeria's major centres of tourism, and the city is at its liveliest during the festive season, when carnival takes over the streets.</p>'''),
 dict(slug='first-time-in-accra', cat='Guides', date='16 Nov 2026', mins=4, img='accra',
      title='First time in Accra? Start here',
      dek='Markets, music, history and the Gulf of Guinea — plus the paperwork to sort before you fly.',
      body='''<p>Ghana's capital is a tapestry of history, culture and coastline — and it's our first international city.</p>
<h2>What to see</h2><ul><li><strong>Independence Square</strong> — a landmark of Ghana's story.</li><li><strong>The National Museum of Ghana</strong> — modern galleries of Ghanaian heritage.</li><li><strong>The markets</strong> — vibrant fabrics and artisan crafts.</li><li><strong>The coast</strong> — beaches along the Gulf of Guinea and tropical sunsets.</li></ul>
<h2>Before you fly</h2><ul><li>Complete the Ghana health declaration.</li><li>Online check-in closes <strong>3 hours</strong> before international departures.</li><li>Regional allowance: <strong>23 kg</strong> checked in Economy, <strong>32 kg</strong> in Premium Economy. Cabin bags are smaller on regional flights — 40 × 30 × 15 cm.</li><li>Our Accra customer office is at Kotoka International Airport, Terminal 3.</li></ul>'''),
 dict(slug='a-weekend-in-uyo', cat='Guides', date='2 Nov 2026', mins=4, img='uyo',
      title='A weekend in Uyo, where it all began',
      dek='Beaches, golf, carnival and the culture of Akwa Ibom.',
      body='''<p>Our home city is the gateway to the Niger Delta, and Akwa Ibom is fast becoming one of Nigeria's favourite places to visit.</p>
<h2>Sun and sand</h2><p><strong>Ibeno Beach</strong> stretches to James Town on the Atlantic, with room for water sports and long walks.</p>
<h2>Tee off</h2><p>The <strong>Ibom Hotel &amp; Golf Resort</strong> is the state's famous resort and course. Bringing clubs? Golf bags travel with a 15 kg free allowance.</p>
<h2>Culture</h2><p>Visit the <strong>Ibibio Museum</strong>, and if you can, time your trip for the <strong>Ibom Carnival</strong> — a celebration of colourful Nigerian culture.</p>'''),
 dict(slug='baggage-rules-simply', cat='Tips', date='22 Nov 2026', mins=3, img='baggage',
      title='Packing for your flight: our baggage rules, simply',
      dek='How much you can bring, in plain words.',
      body='''<h2>Domestic flights</h2><ul><li><strong>Economy:</strong> one checked bag up to 20 kg.</li><li><strong>Premium Economy:</strong> up to 30 kg.</li><li>Cabin: a handbag or laptop bag, plus a small trolley up to 56 × 45 × 25 cm and 7 kg.</li></ul>
<h2>Flights to Accra</h2><ul><li><strong>Economy:</strong> up to 23 kg. <strong>Premium Economy:</strong> up to 32 kg.</li><li>Cabin bags are smaller: 40 × 30 × 15 cm and 7 kg.</li></ul>
<h2>Three things people forget</h2><ul><li>Smart bags with lithium batteries can't go in the hold.</li><li>Keep valuables in the cabin.</li><li>Need more space? Buy extra allowance online in 20 kg pieces.</li></ul><p><a href="/travel-information/baggage">See the full baggage guide</a></p>'''),
 dict(slug='online-check-in-step-by-step', cat='Tips', date='10 Nov 2026', mins=2, img='checkin',
      title='Online check-in, step by step',
      dek='From 24 hours before you fly to the counter on the day.',
      body='''<ol><li><strong>24 hours before:</strong> online check-in opens. Choose your seat if you haven't already.</li><li><strong>Get your boarding pass:</strong> print it or download it to your phone.</li><li><strong>Domestic flights:</strong> collect a printed boarding pass at the check-in counter before boarding — even if you checked in online.</li><li><strong>Bags to check?</strong> Drop them at the desk. Excess fees are paid at the counter.</li></ol>
<p>Online check-in closes 2 hours before domestic and 3 hours before international departures, and you can't check in online once airport check-in has opened.</p><p><a href="/check-in">Check in now</a></p>'''),
 dict(slug='how-gold-stars-work', cat='Tips', date='4 Nov 2026', mins=3, img='flyer',
      title='How Ibom Flyer gold stars work',
      dek='Earn on every flight, then spend on tickets, upgrades and date changes.',
      body='''<p>Every Ibom Flyer member earns gold stars when they fly. Here's how to make them count.</p>
<h2>Spend them</h2><ul><li>One-way Economy ticket (domestic): <strong>18,000</strong> stars</li><li>One-way Premium Economy (domestic): <strong>28,000</strong></li><li>Cabin upgrade (domestic): <strong>10,000</strong></li><li>Date change or no-show (domestic): <strong>3,000</strong></li></ul>
<h2>Climb the tiers</h2><p>Reach <strong>25,000</strong> tier stars for Orange — with priority check-in, boarding and baggage, plus 15% bonus stars — and <strong>40,000</strong> for Top, which adds a complimentary cabin upgrade and 10 kg extra baggage.</p><p><a href="/account/create">Create an account</a></p>'''),
]
CATS = ['News','Guides','Tips']

def card(p, cls=''):
    return f'''<a class="bcard {cls} rv" href="/blog/{p["slug"]}" data-cat="{p["cat"]}"><div class="media">{ph(p["img"])}</div><div class="bbody"><span class="bmeta"><span class="tag {"o" if p["cat"]=="News" else ""}">{p["cat"]}</span>{p["date"]} · {p["mins"]} min read</span><h3>{p["title"]}</h3><p>{p["dek"]}</p></div></a>'''

def corner_html():
    """Blog corner block for the homepage."""
    feat = POSTS[3]; side = [POSTS[0], POSTS[4], POSTS[6], POSTS[1]]
    li = ''.join(f'<a class="bline" href="/blog/{p["slug"]}"><div class="ph" data-img="{p["img"]}"></div><div><span class="bmeta"><b>{p["cat"]}</b> · {p["date"]}</span><h4>{p["title"]}</h4></div></a>' for p in side)
    return f'''<div class="corner">
  <a class="bfeature rv" href="/blog/{feat["slug"]}">{ph(feat["img"])}<div><span class="tag w">{feat["cat"]} · {feat["mins"]} min read</span><h3>{feat["title"]}</h3><p>{feat["dek"]}</p><span class="link" style="color:#fff">Read the guide <span class="arr">→</span></span></div></a>
  <div class="blist">{li}<a class="btn btn-line btn-block" href="/blog" style="margin-top:14px">Visit the blog corner</a></div>
</div>'''

def build():
    feat = POSTS[3]
    grid = ''.join(card(p) for p in POSTS if p is not feat)
    body = f'''<section class="page-hero"><div class="wrap"><nav class="crumbs"><a href="/">Home</a><span>Blog</span></nav><span class="kicker"><i></i>The blog corner</span><h1 class="display h1" style="margin-top:14px">Stories, guides &amp; <em>news</em></h1><p class="lead">City guides, travel tips and the latest from Ibom Air.</p></div></section>
<section class="block" style="padding-top:48px"><div class="wrap">
  <a class="bfeature wide rv" href="/blog/{feat["slug"]}">{ph(feat["img"])}<div><span class="tag w">Featured · {feat["cat"]}</span><h3>{feat["title"]}</h3><p>{feat["dek"]}</p><span class="link" style="color:#fff">Read <span class="arr">→</span></span></div></a>
  <div class="chips" id="blogCats" style="margin:40px 0 24px"><button class="on" data-c="">All</button>{''.join(f'<button data-c="{c}">{c}</button>' for c in CATS)}</div>
  <div class="bgrid" id="blogGrid">{grid}</div>
</div></section>
<script>document.addEventListener('DOMContentLoaded',()=>{{const set=c=>{{document.querySelectorAll('#blogCats button').forEach(x=>x.classList.toggle('on',x.dataset.c===c));document.querySelectorAll('#blogGrid .bcard').forEach(d=>d.hidden=c&&d.dataset.cat!==c)}};document.querySelectorAll('#blogCats button').forEach(b=>b.onclick=()=>set(b.dataset.c));const q=new URLSearchParams(location.search).get('c');if(q)set(q)}})</script>'''
    page('/blog/index.html', 'Blog', body, cur='about')

    for p in POSTS:
        rel = [q for q in POSTS if q is not p and q['cat']==p['cat']][:3]
        if len(rel)<3: rel += [q for q in POSTS if q is not p and q not in rel][:3-len(rel)]
        src = f'<div class="callout" style="margin-top:28px">{ic("info")}<span>Summary for this concept. Read the original announcement on <a href="{OFF}" target="_blank" rel="noopener">ibomair.com</a>.</span></div>' if p.get('official') else '<p class="note" style="margin-top:28px">Concept editorial written for this redesign, using information published by Ibom Air.</p>'
        body = f'''<article>
<section class="post-hero"><div class="wrap narrow"><nav class="crumbs" style="font-size:13px;color:var(--ink-3);margin-bottom:18px"><a href="/">Home</a> / <a href="/blog">Blog</a> / {p["cat"]}</nav>
  <span class="bmeta"><span class="tag {"o" if p["cat"]=="News" else ""}">{p["cat"]}</span>{p["date"]} · {p["mins"]} min read</span>
  <h1 class="display" style="font-size:clamp(34px,4.4vw,56px);margin:16px 0 14px">{p["title"]}</h1><p class="lead">{p["dek"]}</p></div>
  <div class="wrap"><div class="post-img">{ph(p["img"])}</div></div></section>
<section style="padding:56px 0 40px"><div class="wrap narrow prose">{p["body"]}{src}
  <div class="divider"></div><div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><span class="note" style="margin:0">Share</span><button class="btn btn-line btn-sm demo-link" data-msg="Sharing is part of the concept.">WhatsApp</button><button class="btn btn-line btn-sm demo-link" data-msg="Sharing is part of the concept.">X</button><button class="btn btn-line btn-sm demo-link" data-msg="Link copying is part of the concept.">Copy link</button></div></div></section>
</article>
<section class="block paper" style="padding:72px 0"><div class="wrap"><div class="sec-head"><h2 class="h2" style="font-size:32px">Keep <em>reading</em></h2><a class="link" href="/blog">All stories <span class="arr">→</span></a></div><div class="bgrid">{''.join(card(q) for q in rel)}</div></div></section>'''
        page(f'/blog/{p["slug"]}.html', p['title'], body, cur='about')
