from tpl import *

TRAVEL = [
 ('Before you fly',[('online-check-in','Online check-in'),('baggage','Baggage'),('restricted-items','Restricted items'),('assistance','Special assistance')]),
 ('In the air',[('on-board','On board'),('fulcrum','Fulcrum inflight magazine')]),
 ('Policies',[('refund-policy','Refund policy'),('ticket-change-policy','Ticket change policy'),('no-show-policy','No-show policy'),('conditions-of-carriage','Conditions of carriage'),('gds-policy','GDS policy'),('adm-policy','ADM policy')]),
]
OFFICIAL = 'https://www.ibomair.com'

def side(cur):
    h = ''
    for g, items in TRAVEL:
        h += f'<h6 style="margin-top:14px">{g}</h6>' + ''.join(f'<a href="/travel-information/{s}" class="{"on" if s==cur else ""}">{t}</a>' for s,t in items)
    return f'<nav class="side-nav" aria-label="Travel information">{h}<h6 style="margin-top:14px">More</h6><a href="/faqs">FAQs</a></nav>'

def travel_page(slug, title, lead, img, content, official):
    body = page_hero(title, lead, [('Travel information','/travel-information'),(title.replace('<em>','').replace('</em>',''),None)], img=img, kicker='Travel information') + f'''
<section class="block" style="padding-top:64px"><div class="wrap with-side">{side(slug)}<article class="prose">{content}
<div class="divider"></div><p class="note">Summarised from Ibom Air's published policy. The official wording always applies: <a href="{OFFICIAL}{official}" target="_blank" rel="noopener">read it on ibomair.com</a>.</p></article></div></section>'''
    page(f'/travel-information/{slug}.html', title.replace('<em>','').replace('</em>',''), body, cur='travel')

def table(head, rows):
    return '<div class="table-wrap" style="margin:6px 0 22px"><table class="table"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'

def build():
    # ---------- Destinations ----------
    cards = ''.join(f'''<a class="ticket rv d{i%3}" href="/destinations/{d[0]}"><div class="media">{ph(d[3])}{'<span class="tag o">International</span>' if d[4]!='Nigeria' else ('<span class="tag w">Home base</span>' if d[0]=='uyo' else '')}</div>
  <div class="t-body"><div class="route"><span>{d[4].upper()}</span><span class="line"></span><span>{d[2]}</span></div><div class="iata">{d[2]}</div><h3>{d[1]}</h3><p>{d[6]}</p></div></a>''' for i,d in enumerate(DEST))
    body = page_hero('Where we <em>fly</em>', 'Six Nigerian cities and Accra, all connected through our home at Uyo.', [('Destinations',None)], img='lagos', kicker='Destinations') + f'''
<section class="block" style="padding-top:64px"><div class="wrap"><div class="grid-3" style="grid-template-columns:repeat(auto-fill,minmax(260px,1fr))">{cards}</div></div></section>'''
    page('/destinations/index.html', 'Destinations', body, cur='dest')

    CITY = {
     'uyo':('Begin your tour of the Niger Delta in Akwa Ibom, fast becoming Nigeria\'s tourism capital, with fresh infrastructure and growing commercial sectors.',
            [('Ibom Carnival','Celebrate colourful Nigerian culture at the state\'s signature carnival.'),('Ibom Hotel & Golf Resort','The famous resort and course, minutes from the city.'),('Ibeno Beach','A long sand beach stretching to James Town on the Atlantic, with water sports.'),('Ibibio Museum','Art and heritage of the Ibibio people.')]),
     'lagos':('A port city and Nigeria\'s most populous conurbation, the second most populous city in Africa, and one of the fastest-growing in the world.',
            [('National Museum Lagos','Cultural artefacts and craftworks on Lagos Island.'),('Freedom Park','A colonial-era prison turned venue for concerts and public events.'),('Lekki Conservation Centre','Canopy walks and nature in the middle of the city.'),('Nike Art Gallery & Tarkwa Bay','Art, then the beach.')]),
     'abuja':('Nigeria\'s capital blends modernity and tradition, rich history, vibrant culture and a reputation for being hospitable and friendly.',
            [('Aso Rock','The granite monolith that frames the city.'),('National Assembly','The iconic dome at the heart of the capital.'),('Millennium Park','Abuja\'s largest public park.'),('Jabi Lake','Waterside dining and evening walks.')]),
     'accra':('Ghana\'s capital is a tapestry of history, culture and coastline, bustling markets, live music, and beaches along the Gulf of Guinea.',
            [('Independence Square','A landmark of Ghana\'s history.'),('National Museum of Ghana','Modern galleries of Ghanaian heritage.'),('Markets','Vibrant fabrics and artisan crafts.'),('The coast','Beaches and tropical sunsets on the Gulf of Guinea.')]),
     'calabar':('The capital of Cross River State sits high on a hill above the Calabar River, rich with culture, history and colonial-era architecture.',
            [('Duke Town Church','Dating from the 19th century, among Nigeria\'s oldest churches.'),('National Museum','Original historical documents and artefacts.'),('Henshaw Town & the waterfront','Calabar\'s oldest, most atmospheric quarters.'),('Calabar Carnival','The city\'s famous festival season.')]),
     'enugu':('Known for its culture, scenery and history, and for being easy on the wallet thanks to a low cost of living.',
            [('Enugu State Museum','A starting point for the region\'s history.'),('Ojukwu House Museum','The Chukwuemeka Odumegwu Ojukwu House Museum.'),('Festivals','Afo-Oha in January, Egba-Eze in February, Nnekeji at harvest.'),('Art','A city where art work is part of everyday life.')]),
     'port-harcourt':('The capital of Rivers State, known for its oil, its rich culture and a vibrant entertainment scene.',
            [('Mile One Market','One of Nigeria\'s biggest street markets, fabrics, outfits, art and food.'),('Port Harcourt Pleasure Park','Boat rides, games and green space for all ages.'),('The Garden City','Parks and tree-lined streets that earned the nickname.'),('Nightlife','A lively entertainment scene after dark.')]),
    }
    for d in DEST:
        slug,name,iata,img,region,airport,tag = d
        intro, sights = CITY[slug]
        others = ''.join(f'<a class="ticket" href="/destinations/{o[0]}"><div class="media">{ph(o[3])}</div><div class="t-body"><div class="iata" style="font-size:30px">{o[2]}</div><h3>{o[1]}</h3></div></a>' for o in DEST if o[0]!=slug)[:4000]
        frm = 'QUO' if slug!='uyo' else 'LOS'
        acts = f'<div class="cine-cta"><a class="btn btn-primary" href="/book/flights?from={frm}&to={iata}&dep=&pax=1&cabin=Y">Find flights to {name} <span class="arr">→</span></a><a class="btn btn-ghost-w" href="/flight-status?from={frm}&to={iata}">Flight status</a></div>'
        hero = page_hero(f'{name}, <em>{tag[0].lower()+tag[1:]}</em>', intro, [('Destinations','/destinations'),(name,None)], img=img, kicker=f'{region} · {iata}', actions=acts)
        hero = hero.replace('<section class="page-hero cine">', f'<section class="page-hero cine tall"><div class="cine-tag" aria-hidden="true"><b>{iata}</b><span>{airport}</span></div>',1)
        body = hero + f'''<section class="block"><div class="wrap">
  <div class="two-col"><div><span class="kicker"><i></i>Things to do</span><h2 class="h2" style="margin:14px 0 26px">What to <em>see</em></h2><div class="help-list" style="grid-template-columns:1fr">{''.join(f'<div style="display:flex;gap:18px;padding:18px 0;border-bottom:1px solid var(--line)"><span class="ic" style="width:40px;height:40px;border-radius:50%;background:var(--paper);display:grid;place-items:center;flex:none;font-weight:600;color:var(--orange)">{i+1}</span><div><b>{t}</b><span>{s}</span></div></div>' for i,(t,s) in enumerate(sights))}</div></div>
  <div class="card soft"><span class="kicker"><i></i>Getting there</span><dl class="dl" style="margin-top:16px"><dt>Airport</dt><dd>{airport}</dd><dt>Code</dt><dd>{iata}</dd><dt>Region</dt><dd>{region}{' · regional route' if region!='Nigeria' else ' · domestic'}</dd><dt>Checked bag</dt><dd>{'23 kg Economy · 32 kg Premium' if region!='Nigeria' else '20 kg Economy · 30 kg Premium'}</dd></dl>
  {'<div class="callout warn" style="margin-top:18px">'+ic('info')+'<span>Travelling to Ghana? Complete the Ghana health declaration before you fly. Online check-in closes 3 hours before international departures.</span></div>' if region!='Nigeria' else ''}</div></div>
  <div class="divider" style="margin:72px 0 40px"></div>
  <div class="sec-head"><h2 class="h2" style="font-size:32px">More places to <em>go</em></h2><a class="link" href="/destinations">All destinations <span class="arr">→</span></a></div>
  <div class="rail" style="grid-auto-columns:calc((100% - 60px)/4)">{''.join(f'<a class="ticket" href="/destinations/{o[0]}"><div class="media">{ph(o[3])}</div><div class="t-body"><div class="route"><span>{o[4].upper()}</span><span class="line"></span><span>{o[2]}</span></div><div class="iata" style="font-size:30px">{o[2]}</div><h3>{o[1]}</h3></div></a>' for o in DEST if o[0]!=slug)}</div>
</div></section>'''
        page(f'/destinations/{slug}.html', name, body, cur='dest')

    # ---------- Travel information index ----------
    cards = ''
    blurbs = {'online-check-in':'Opens 24 hours before departure','baggage':'Allowances, excess and special items','restricted-items':'Dangerous goods and smart bags','assistance':'Reduced mobility and special needs','on-board':'Boarding, seating, food and safety','fulcrum':'Our inflight magazine','refund-policy':'Voluntary and involuntary refunds','ticket-change-policy':'Change up to 4 hours before','no-show-policy':'Cancel at least 4 hours before','conditions-of-carriage':'The terms of your journey','gds-policy':'For travel agents','adm-policy':'Agency debit memos'}
    for g, items in TRAVEL:
        cards += f'<h2 class="h3" style="margin:40px 0 16px">{g}</h2><div class="grid-3">' + ''.join(f'<a class="card rv" href="/travel-information/{s}" style="display:flex;justify-content:space-between;align-items:center;gap:12px"><div><b style="color:var(--deep)">{t}</b><p class="note" style="margin:4px 0 0">{blurbs[s]}</p></div><span class="arr" style="color:var(--orange)">→</span></a>' for s,t in items) + '</div>'
    body = page_hero('Travel <em>information</em>', 'Everything to know before you fly, in the air and after you land.', [('Travel information',None)], img='baggage', kicker='Plan ahead') + f'<section class="block" style="padding-top:24px"><div class="wrap">{cards}</div></section>'
    page('/travel-information/index.html', 'Travel information', body, cur='travel')

    travel_page('online-check-in','Online <em>check-in</em>','Confirm your seat and get your boarding pass on our website or app.','checkin', f'''
<p>Online check-in is how you confirm your seat and get a boarding pass through our website or mobile app.</p>
<div class="grid-3" style="margin:24px 0"><div class="card soft"><div class="stat"><b>24 h</b><span>Online check-in opens before departure</span></div></div><div class="card soft"><div class="stat"><b>2 h</b><span>Closes before domestic flights</span></div></div><div class="card soft"><div class="stat"><b>3 h</b><span>Closes before international flights</span></div></div></div>
<h2>On the day</h2>
<ul><li><strong>Domestic airports in Nigeria:</strong> print your boarding pass at the check-in counter before boarding, even if you checked in online.</li><li><strong>Some international airports:</strong> with no bags to check, you may go straight to the gate.</li><li><strong>Checking bags?</strong> Check in online, then drop your bags at the airport desk. Any excess baggage fees are paid at the counter.</li></ul>
<h2>Good to know</h2>
<ul><li>You can choose a seat when you check in online within the check-in window.</li><li>You can't check in online once airport check-in has opened.</li><li>For safety and security, you must complete check-in yourself.</li><li>Once checked in, you can print or download your boarding pass.</li></ul>
<p><a href="/check-in">Check in now</a></p>''','/travel-information/online-check-in-process/')

    travel_page('baggage','<em>Baggage</em>','Free allowances by cabin and route, plus what to know about extra and special items.','baggage', f'''
<h2>Domestic allowance</h2>
{table(['Cabin','Checked baggage','Cabin baggage'],[['<b>Economy</b>','1 piece up to 20 kg','1 handbag or laptop bag (under seat) and 1 small trolley or bigger cabin bag up to 56 × 45 × 25 cm and 7 kg'],['<b>Premium Economy</b>','1 piece up to 30 kg','1 handbag or laptop bag and 1 small trolley or bigger cabin bag up to 56 × 45 × 25 cm and 7 kg'],['<b>Infant</b> (both cabins)','1 piece up to 10 kg','A baby care bag within the cabin gauge']])}
<h2>Regional allowance (Accra)</h2>
{table(['Cabin','Checked baggage','Cabin baggage'],[['<b>Economy</b>','Up to 23 kg','1 handbag or laptop bag and 1 small trolley or bigger cabin bag up to 40 × 30 × 15 cm and 7 kg'],['<b>Premium Economy</b>','Up to 32 kg','1 handbag or laptop bag and 1 small trolley or bigger cabin bag up to 40 × 30 × 15 cm and 7 kg'],['<b>Infant</b> (both cabins)','1 piece up to 10 kg','A baby care bag up to 40 × 30 × 15 cm and 7 kg']])}
<p>On busy flights, a bigger cabin bag may be taken for priority hold loading, subject to cabin space.</p>
<h2>Excess and large items</h2>
<ul><li>Excess baggage is charged per extra kilogram at the prevailing rate, advised at the counter.</li><li>Extra allowance can be bought online in 20 kg pieces.</li><li>A single piece over 32 kg must be pre-booked at least 24 hours before the flight (48 hours for regional), subject to space.</li><li>Items of unusual size or shape must be pre-booked at least 48 hours ahead.</li></ul>
<h2>Special items</h2>
<ul><li><strong>Golf bags:</strong> 15 kg free; pay per kilogram above that.</li><li><strong>Sports and musical equipment:</strong> carried as checked baggage, in protective hard cases.</li><li><strong>Infant buggy, pushchair or car seat</strong> (under 2s): carried free.</li><li><strong>Wheelchair and one walking aid:</strong> carried free; pre-book at least 24 hours ahead; motorised chairs at least 48 hours ahead with battery details. Spillable batteries aren't accepted.</li><li><strong>Wet or frozen goods:</strong> in an insulated, aluminium-lined freezer bag, professionally wrapped at the airport. Coolers aren't accepted.</li></ul>
<div class="callout">{ic('info')}<span>Keep valuables, fragile and perishable items in your cabin bag, Ibom Air isn't liable for their loss or damage in the hold.</span></div>''','/travel-information/baggage/')

    travel_page('restricted-items','Restricted <em>items</em>','Some everyday things can be dangerous in the air. Here\'s what needs care, or can\'t fly at all.','assist', f'''
<p>Restricted and dangerous goods are articles or substances that could pose a risk to health, safety, property or the environment. Some are everyday items; many need special packing or are limited in quantity, in the hold or the cabin.</p>
<h2>Smart baggage</h2>
<p>Smart bags contain a lithium battery or power bank, to charge devices, weigh the bag or move it. <strong>Smart bags are not accepted as checked baggage on any Ibom Air flight.</strong> Where allowed in the cabin, you're responsible for making sure they meet the rules.</p>
<h2>Never in your bags</h2>
<ul><li>Flammable liquids, creams, powders and aerosols</li><li>Firearms and explosives</li><li>Toxic substances</li><li>Ink and toner cartridges</li><li>Sharp objects and workman's tools</li></ul>
<div class="callout warn">{ic('info')}<span>Not sure about something? Email <a href="mailto:reservations@ibomair.com">reservations@ibomair.com</a> well before your flight.</span></div>''','/travel-information/restricted-items/')

    travel_page('assistance','Special <em>assistance</em>','We\'ll always do our best to make every journey safe and comfortable.','assist', f'''
<p>If you need assistance due to a disability, reduced mobility or any other reason, let us know during or after booking.</p>
<div class="grid-2" style="margin:24px 0"><div class="card soft"><div class="stat"><b>48 h</b><span>Tell us at least this long before departure</span></div></div><div class="card soft"><div class="stat"><b>2 h</b><span>Arrive at least this early to check in</span></div></div></div>
<ul><li>Tell us what you need at check-in, while boarding and on board. We may not be able to help at short notice.</li><li>Bringing support items on board? Tell us so we can assign a suitable seat in advance.</li><li>Our cabin crew can't help with personal needs on board, such as feeding or using the toilet.</li><li>Airport facilities vary, so check with your departure and arrival airports too.</li></ul>
<p><a href="/contact">Contact us to arrange assistance</a></p>''','/travel-information/assistance/')

    travel_page('on-board','On <em>board</em>','A quick, organised boarding, then comfort all the way.','onboard', f'''
<h2>Boarding</h2><p>We aim to board Premium Economy first, then passengers needing special assistance and those travelling with children aged 5 or under.</p>
<h2>Seating</h2><p>Advance seat assignment is available on every flight, choose when you book or later in <a href="/manage-booking">Manage booking</a>.</p>
<h2>Food and drinks</h2><div class="grid-2" style="margin:10px 0 22px"><div class="card soft"><b>Economy</b><p class="note">Complimentary fresh snacks and beverages.</p></div><div class="card soft"><b>Premium Economy</b><p class="note">A variety of enhanced inflight services.</p></div></div>
<h2>Safety and security</h2><p>Safety is our number one priority. Please watch the pre-flight safety demonstration and read the safety card in your seat pocket.</p>
<h2>Cabin air</h2><p>Our aircraft are fitted with high-efficiency particulate air (HEPA) filters for the best possible cabin air quality.</p>''','/travel-information/on-board/')

    def ordn(n): return f"{n}{'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')}"
    def mag_url(n): return 'https://iafulcrum.com/mag/' if n==20 else f'https://iafulcrum.com/mag/{ordn(n)}-edition/'
    mags = ''.join(f'<a class="mag" href="{mag_url(n)}" target="_blank" rel="noopener"><span class="mag-cover"><img data-src="mag{n}" data-w="640" alt="Cover of Fulcrum, {ordn(n)} edition" loading="lazy"></span><span class="mag-meta"><b>{ordn(n)} edition</b><small>Read on iafulcrum.com ↗</small></span></a>' for n in range(19,11,-1))
    travel_page('fulcrum','<em>Fulcrum</em> magazine','Our inflight magazine, your companion at 30,000 feet.','sky', f'''
<p>Fulcrum is your gateway to inspiration in the air: destination features, food from every corner of the world, lifestyle, wellness and entertainment, and thoughtful stories that enrich your journey. Pick up a copy in your seat pocket, or read every edition online.</p>
<div class="mag-feature"><a class="mag-hero" href="{mag_url(20)}" target="_blank" rel="noopener"><img data-src="mag20" data-w="640" alt="Cover of Fulcrum, 20th edition"></a>
  <div><span class="kicker"><i></i>Latest edition</span><h2 class="h3" style="margin:10px 0 8px;font-size:28px">The <em>20th</em> edition is on board</h2><p class="note" style="margin:0 0 20px">On every Ibom Air flight now, and free to read online.</p><a class="btn btn-primary" href="{mag_url(20)}" target="_blank" rel="noopener">Read the latest issue</a></div></div>
<h2>Previous editions</h2><div class="mag-grid">{mags}</div>
<p class="note">Covers © Fulcrum magazine. Editions open on iafulcrum.com, the magazine's own site.</p>''','/travel-information/fulcrum-inflight-magazine/')

    travel_page('refund-policy','Refund <em>policy</em>','Know whether your fare is refundable, and what you\'ll get back, before you book.','updates', f'''
<p>Not all fares are fully refundable, and some aren't refundable at all. Your fare rules show refund eligibility and any charges, and specific fare rules take priority over general ones.</p>
<h2>How to request a refund</h2><p>If you booked directly with Ibom Air, email the Customer Contact Center at <a href="mailto:reservations@ibomair.com">reservations@ibomair.com</a>.</p>
<h2>General rules</h2>
{table(['Situation','Refund'],[['Voluntary refund before the flight','Full ticketed fare less a <b>25% surcharge</b> and any outstanding penalties'],['Requested 2 hours or less before departure, or after','Treated as a <b>no-show refund</b>, 50% surcharge, less outstanding penalties'],['Schedule or flight disruption by the airline','Involuntary refund at <b>100%</b> of the ticket fare'],['Proven death of the traveller','<b>100%</b> of the unused ticket to the identified family relative']])}''','/travel-information/ibom-air-refund-policy/')

    travel_page('ticket-change-policy','Ticket change <em>policy</em>','Plans change. Most flights can be changed online without calling us.','schedule', f'''
<div class="grid-2" style="margin:0 0 24px"><div class="card soft"><div class="stat"><b>4 h</b><span>Change your flight up to this long before departure</span></div></div><div class="card soft"><div class="stat"><b>Online</b><span>Website, app, phone or email</span></div></div></div>
<p>Please change or cancel as soon as you know you won't travel, it frees seats for others and helps keep fares low.</p>
<h2>How to change</h2><ul><li>Online at ibomair.com or in the mobile app</li><li>By phone on 0700 12 FLYIBOM (0700-123-594-266)</li><li>By email to <a href="mailto:reservations@ibomair.com">reservations@ibomair.com</a></li></ul>
<h2>Fees and validity</h2><ul><li>You may pay a non-refundable change fee plus any fare difference.</li><li>A change doesn't extend your ticket's validity; all travel must be completed within the original validity period.</li><li>Some tickets are non-refundable or non-changeable. Check your ticket's terms.</li></ul>''','/travel-information/ibom-air-ticket-change-policy/')

    travel_page('no-show-policy','No-show <em>policy</em>','Not travelling? Cancel at least 4 hours before departure.','clouds', f'''
<p>If you don't plan to travel, please cancel your reservation at least <strong>4 hours</strong> before the flight's original scheduled departure time. If you don't, your itinerary will be cancelled.</p>
<h2>What happens to your ticket</h2><ul><li><strong>Premium Diamond, Gold, Silver, Ibom Flex and Ibom Discount fares:</strong> the ticket value moves into a residual Electronic Miscellaneous Document for future travel within the original ticket's validity. Unused funds are forfeited after expiry. No-show fees and penalties apply on reissue or refund.</li><li><strong>Ibom Flyer redemption tickets:</strong> gold stars are kept for reissue or rescheduling, subject to penalties and programme rules.</li></ul>
<p>This doesn't apply where you're eligible for a refund due to a significant delay or change (generally 3+ hours domestic, 6+ hours international) or a cancellation.</p>
<p><strong>Partner itineraries:</strong> check the partner airline's own no-show policy.</p>''','/travel-information/ibom-air-no-show-policy/')

    arts = ['Definitions','General','Tickets','Fares, taxes, fees and charges','Reservations','Onward connections','Check-in and boarding','Refusal and limitation of carriage','Baggage','Schedules, delays, cancellations of flights','Refunds','On-board conduct','Arrangements for additional services']
    travel_page('conditions-of-carriage','Conditions of <em>carriage</em>','The terms that apply to every journey with Ibom Air.','tail', f'''
<p>The Conditions of Carriage set out the rights and responsibilities of passengers and the airline. They're organised into the articles below.</p>
<ol>{''.join(f'<li>{a}</li>' for a in arts)}<li>…and further articles in the full document</li></ol>
<div class="callout">{ic('book')}<span>This is a legal document. Read the complete, current version on <a href="{OFFICIAL}/conditions-of-carriage/" target="_blank" rel="noopener">ibomair.com</a>.</span></div>''','/conditions-of-carriage/')

    gds = ['Application of the general distribution policy','Authorisation to sell Ibom Air transportation','Ibom Air policies and procedures','Fares available through GDS','Not available through GDS reservations','Carrier distribution policy','Ibom Flyer numbers in a reservation','Ibom Flyer redemption tickets in GDS channels','No-show policy fares','Fare information']
    travel_page('gds-policy','GDS <em>policy</em>','Ibom Air\'s general distribution policy for travel agents and GDS subscribers.','schedule', f'''
<p>For travel agencies selling Ibom Air through a global distribution system. The policy covers:</p><ol>{''.join(f'<li>{a}</li>' for a in gds)}<li>…and further sections in the full document</li></ol>
<div class="callout">{ic('book')}<span>Agents should always refer to the current policy on <a href="{OFFICIAL}/gds_policy/" target="_blank" rel="noopener">ibomair.com</a>.</span></div>''','/gds_policy/')

    travel_page('adm-policy','ADM <em>policy</em>','How Ibom Air audits GDS bookings and issues agency debit memos.','updates', f'''
<h2>Booking policy enforcement</h2><p>Ibom Air audits all GDS bookings for compliance with its policies and procedures. Violations of ticketing policies and procedures result in an Agency Debit Memo (ADM), sent through BSP for the value of the violation.</p>
<ul><li>A service charge is levied for each ADM to cover the cost of the audit process.</li><li>For repeat violations, Ibom Air may revoke an agent's ability to sell its services.</li></ul>
<div class="callout">{ic('book')}<span>Read the full ADM policy on <a href="{OFFICIAL}/adm_policy/" target="_blank" rel="noopener">ibomair.com</a>.</span></div>''','/adm_policy/')

    # ---------- FAQs ----------
    faqs = [
     ('Travel documents','What documents do I need to travel on Ibom Air?','A valid government-issued or company-issued photo ID is required for all passengers.'),
     ('Travel documents','Does my child need an ID to fly?','Yes, all children must present a photo ID to board. A birth certificate may be used for infants.'),
     ('Booking','What ages are eligible for infant and child tickets?','Children under 2 are infants and sit on the accompanying adult\'s lap. Children aged 2 to 11 are eligible for child tickets.'),
     ('Booking','How do I make changes to my booking?','Use <a href="/manage-booking">Manage booking</a>, or call Ibom Air reservations. Changes can be made up to 4 hours before departure.'),
     ('Booking','Can I reserve my seat in advance?','Yes. Choose seats when you book or later in Manage booking.'),
     ('Health','Can I travel while pregnant?','We recommend all pregnant passengers consult their doctor before flying. From 28 weeks, a valid, dated medical report confirming fitness to fly is required, valid up to 33 weeks. Passengers 34 weeks pregnant and above can\'t be accepted. A waiver must be signed.'),
     ('Health','How recent must a fit-to-fly certificate be?','Other fit-to-fly certificates must be issued no earlier than 72 hours before the travel date.'),
     ('Check-in','When does online check-in open?','24 hours before departure. It closes 2 hours before domestic and 3 hours before international flights.'),
     ('Check-in','Do I need a printed boarding pass?','For all domestic flights in Nigeria, yes. Print it at the check-in counter even if you checked in online.'),
     ('Baggage','How much baggage can I bring?','Domestic: 20 kg in Economy and 30 kg in Premium Economy. Regional: 23 kg and 32 kg. See <a href="/travel-information/baggage">Baggage</a> for cabin bags.'),
     ('Ibom Flyer','Who can join Ibom Flyer?','Anyone aged 16 or over who has flown Ibom Air.'),
     ('Ibom Flyer','How do I move up a tier?','Orange Flyer needs 25,000 tier gold stars; Top Flyer needs 40,000.'),
    ]
    cats = list(dict.fromkeys(c for c,_,_ in faqs))
    acc = ''.join(f'<details data-cat="{c}"><summary>{q}</summary><div class="a">{a}</div></details>' for c,q,a in faqs)
    body = page_hero('Frequently asked <em>questions</em>', 'Quick answers about documents, booking, check-in, baggage and Ibom Flyer.', [('FAQs',None)], img='faq', kicker='Help') + f'''
<section class="block" style="padding-top:56px"><div class="wrap narrow" style="max-width:900px">
  <div class="chips" id="faqCats" style="margin-bottom:20px"><button class="on" data-c="">All</button>{''.join(f'<button data-c="{c}">{c}</button>' for c in cats)}</div>
  <div class="acc" id="faqList">{acc}</div>
  <div class="card soft" style="margin-top:40px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap"><div><b>Still need help?</b><p class="note" style="margin:4px 0 0">Customer service, 7am to 5pm WAT.</p></div><a class="btn btn-green" href="/contact">Contact us</a></div>
</div></section>
<script>document.addEventListener('DOMContentLoaded',()=>{{document.querySelectorAll('#faqCats button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('#faqCats button').forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('#faqList details').forEach(d=>d.hidden=b.dataset.c&&d.dataset.cat!==b.dataset.c)}})}})</script>'''
    page('/faqs.html', 'FAQs', body, cur='travel')

    # ---------- Ibom Flyer ----------
    Y,N = '<span class="ok-c">✓</span>','<span class="no-c">✕</span>'
    ben = [('Earn gold stars',Y,Y,Y),('Redeem gold stars',Y,Y,Y),('Dedicated help desk line',Y,Y,Y),('Earn patronage bonus',Y,Y,Y),('Date change',Y,Y,Y),('No-show',Y,Y,Y),('Gift a ticket using gold stars',Y,Y,Y),('Priority check-in (premium line)',N,Y,Y),('Membership bonus',N,'15% extra stars','25% extra stars'),('Priority boarding',N,Y,Y),('Priority baggage handling',N,Y,Y),('Extra baggage allowance',N,N,'10 kg'),('Complimentary cabin upgrade',N,N,Y),('Waitlist priority',N,N,Y),('Invitations to exclusive events',N,N,Y)]
    acts = '<div class="cine-cta"><a class="btn btn-primary" href="/account/create">Create an account <span class="arr">→</span></a><a class="btn btn-ghost-w" href="/account/login">Log in</a></div>'
    body = page_hero('Ibom <em>Flyer</em>', 'Our loyalty programme recognises and rewards you for flying with us. Earn gold stars every time you travel, for exclusive benefits, priority services and a more rewarding journey.', [('Ibom Flyer',None)], img='flyer', kicker='Rewarding your loyalty', actions=acts).replace('<section class="page-hero cine">','<section class="page-hero cine tall"><div class="cine-card" aria-hidden="true"><div class="member-card"><img src="/assets/img/logo-light.png" alt=""><div class="num">QI 0042 7719</div><div class="row"><div>Member<b>Ada Okon</b></div><div style="text-align:right">Tier<b>Green Flyer</b></div></div></div></div>',1) + f'''
<section class="block" id="tiers"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i></i>Three tiers</span><h2 class="h2">Climb <em>higher</em></h2></div></div>
  <div class="grid-3" style="margin-bottom:40px">
    <div class="card"><div class="member-card" style="transform:none;max-width:none;margin-bottom:18px"><img src="/assets/img/logo-light.png" alt=""><div class="row"><div>Tier<b>Green Flyer</b></div></div></div><b>From your first flight</b><p class="note">Every member starts here.</p></div>
    <div class="card"><div class="member-card orange" style="transform:none;max-width:none;margin-bottom:18px"><img src="/assets/img/logo-light.png" alt=""><div class="row"><div>Tier<b>Orange Flyer</b></div></div></div><b>25,000 tier gold stars</b><p class="note">Priority on the ground, 15% bonus stars.</p></div>
    <div class="card"><div class="member-card top" style="transform:none;max-width:none;margin-bottom:18px"><img src="/assets/img/logo-light.png" alt=""><div class="row"><div>Tier<b>Top Flyer</b></div></div></div><b>40,000 tier gold stars</b><p class="note">Upgrades, extra baggage, 25% bonus stars.</p></div>
  </div>
  {table(['Benefit','Green','Orange','Top'],[[f'<b>{r[0]}</b>',r[1],r[2],r[3]] for r in ben])}
</div></section>
<section class="block paper" id="spend"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i></i>Spend gold stars</span><h2 class="h2">Turn stars into <em>journeys</em></h2></div></div>
  <div class="grid-2">
    <div><h3 class="h3" style="font-size:22px;margin-bottom:12px">Domestic flights</h3>{table(['Reward','Gold stars'],[['One-way Economy ticket','18,000'],['One-way Premium Economy ticket','28,000'],['Cabin upgrade','10,000'],['No-show','3,000'],['Date change','3,000']])}</div>
    <div><h3 class="h3" style="font-size:22px;margin-bottom:12px">Regional flights</h3>{table(['Reward','Gold stars'],[['One-way Economy ticket','30,000'],['One-way Premium Economy ticket','45,000'],['Cabin upgrade','25,000'],['No-show','7,500'],['Date change','7,500']])}</div>
  </div>
  <p class="note">Read the <a href="/ibom-flyer/terms" style="color:var(--green);text-decoration:underline">programme terms</a>. Questions? <a href="mailto:ibomflyersupport@ibomair.com" style="color:var(--green);text-decoration:underline">ibomflyersupport@ibomair.com</a></p>
</div></section>'''
    page('/ibom-flyer/index.html', 'Ibom Flyer', body, cur='flyer')

    body = page_hero('Ibom Flyer <em>terms</em>', 'The terms and conditions that govern the Ibom Flyer programme and its members.', [('Ibom Flyer','/ibom-flyer'),('Terms',None)], img='flyer', kicker='Ibom Flyer') + f'''
<section class="block" style="padding-top:56px"><div class="wrap narrow prose">
<p>These terms govern the relationship between Ibom Flyer and each member. Please read them carefully, they contain important information about your rights and obligations, and the limitations and exclusions that may apply. Ibom Air may amend them from time to time.</p>
<h2>1.1 Enrolment</h2><p>You can apply for membership if you're <strong>16 or over</strong> and have flown Ibom Air, by completing the enrolment form. Every field must be completed:</p><ul><li>Name as it appears on your passport</li><li>Date of birth</li><li>Phone number</li><li>Nationality</li><li>A valid email address</li></ul>
<p>Submitting the form means you accept these terms. You'll get a unique membership number, which identifies you in the programme.</p>
<div class="divider"></div><p class="note">Summary of the opening section. <a href="{OFFICIAL}/ibomflyer-terms/" target="_blank" rel="noopener">Read the full terms on ibomair.com</a>.</p>
</div></section>'''
    page('/ibom-flyer/terms.html', 'Ibom Flyer terms', body, cur='flyer')

    # ---------- About ----------
    vals = ['Excellence','Safety','Team work','Integrity','Passion','Innovation']
    body = page_hero('A world-class African <em>regional airline</em>', 'Ibom Air has set the standard for schedule reliability, on-time performance and excellent customer service since June 2019.', [('About',None)], img='fleet', kicker='Corporate profile') + f'''
<section class="block"><div class="wrap two-col">
  <div class="prose"><h2 style="margin-top:0">About us</h2>
  <p>Ibom Airlines Limited, trading as Ibom Air, received its Air Operator's Certificate from the Nigerian Civil Aviation Authority in <strong>May 2019</strong> to operate scheduled domestic passenger and cargo services, and launched on <strong>7 June 2019</strong>.</p>
  <p>The airline was conceived as a key part of Akwa Ibom State's economic transformation plan, providing capacity and easier access into the state. It is the third leg of the State Government's major aviation investments, alongside Victor Attah International Airport and a world-class maintenance, repair and overhaul (MRO) facility in Uyo.</p>
  <p>Ibom Air is wholly owned by the Akwa Ibom State Government through Akwa Ibom Investment Corporation (AKICORP), and operates as an independent private enterprise with a world-class airline culture.</p></div>
  <div class="card soft"><dl class="dl"><dt>Registered name</dt><dd>Ibom Airlines Limited</dd><dt>RC number</dt><dd>1098044</dd><dt>Corporate office</dt><dd>Victor Attah International Airport, Uyo</dd><dt>Launched</dt><dd>7 June 2019</dd><dt>Fleet</dt><dd>Bombardier CRJ900 · Airbus A220-300</dd><dt>Certification</dt><dd>IOSA registered · IATA member</dd></dl></div>
</div></section>
<section class="block paper"><div class="wrap">
  <div class="grid-2"><div class="card"><span class="kicker"><i></i>Vision</span><h2 class="h3" style="margin-top:12px">To be a world-class African regional airline.</h2></div><div class="card"><span class="kicker"><i></i>Mission</span><h2 class="h3" style="margin-top:12px">To build a safe, service-focused and profitable airline.</h2></div></div>
  <h2 class="h2" style="margin:56px 0 22px">Our <em>values</em></h2><div class="grid-3">{''.join(f'<div class="card rv d{i%3}"><span style="font-size:13px;font-weight:600;color:var(--orange)">0{i+1}</span><h3 class="h3" style="margin-top:8px">{v}</h3></div>' for i,v in enumerate(vals))}</div>
</div></section>
<section class="block"><div class="wrap"><div class="grid-3">
  <a class="card" href="/about/on-time-performance"><b>On-time performance</b><p class="note">Monthly reliability and punctuality figures.</p><span class="link">View the data <span class="arr">→</span></span></a>
  <a class="card" href="/about/news"><b>News & updates</b><p class="note">Results, appointments and partnerships.</p><span class="link">Read news <span class="arr">→</span></span></a>
  <a class="card" href="/about/careers"><b>Careers</b><p class="note">Increase your career altitude.</p><span class="link">Join us <span class="arr">→</span></span></a>
</div><p class="note" style="margin-top:24px">Board of Directors profiles are on <a href="{OFFICIAL}/corporate/" style="color:var(--green);text-decoration:underline" target="_blank" rel="noopener">ibomair.com</a>.</p></div></section>'''
    page('/about/index.html', 'Corporate profile', body, cur='about')

    otp = [('Jan','1,020','772','248','87%','76%'),('Feb','772','645','127','64%','94%'),('Mar','962','900','62','85%','94%'),('Apr','803','580','223','62%','72%'),('May','908','788','120','94%','87%'),('Jun','864','722','142','95%','84%'),('Jul','925','755','170','87%','82%'),('Aug','1,016','862','154','83%','85%'),('Sep','991','890','101','87%','90%'),('Oct','1,020','847','173','78%','83%'),('Nov','1,012','818','194','88%','81%')]
    bars = ''.join(f'<div class="otp-bar" style="display:flex;flex-direction:column;align-items:center;gap:8px;flex:1"><div style="height:200px;width:100%;max-width:36px;background:var(--paper);border-radius:8px;display:flex;align-items:flex-end;overflow:hidden"><div class="rv" style="width:100%;height:{r[5][:-1]}%;background:linear-gradient(var(--orange),var(--green));border-radius:8px"></div></div><small style="font-size:12px;color:var(--ink-3)">{r[0]}</small><b style="font-size:13px;color:var(--deep)">{r[5]}</b></div>' for r in otp)
    body = page_hero('On-time <em>performance</em>', 'How often we fly as scheduled, and how often we leave on time, published month by month.', [('About','/about'),('On-time performance',None)], img='fleet', kicker='Reporting') + f'''
<section class="block" style="padding-top:56px"><div class="wrap">
  <div class="grid-2" style="margin-bottom:32px"><div class="card soft"><div class="stat"><b>88%</b><span>Schedule reliability · November 2025</span></div></div><div class="card soft"><div class="stat"><b>81%</b><span>On-time performance · November 2025</span></div></div></div>
  <div class="card" style="margin-bottom:32px"><h2 class="h3" style="font-size:22px">On-time performance, 2025</h2><div class="otp-bars" style="display:flex;gap:8px;margin-top:22px;align-items:flex-end">{bars}</div></div>
  {table(['Month','Flights operated','On-time departures','Delayed (15+ min)','Schedule reliability','On-time performance'],[[f'<b>{r[0]} 2025</b>']+list(r[1:]) for r in otp])}
  <p class="note">Figures as published by Ibom Air (latest available: November 2025). <a href="{OFFICIAL}/on-time-performance-reporting/" style="color:var(--green);text-decoration:underline" target="_blank" rel="noopener">See earlier years on ibomair.com</a>.</p>
</div></section>'''
    page('/about/on-time-performance.html', 'On-time performance', body, cur='about')

    news = [('news1','20 Nov 2026','Ibom Air sustains profitability, ratifies appointment of two executive directors','Ibom Airlines Limited reports a profit of ₦5.485 billion for the financial year, and confirms two executive director appointments.'),
            ('news2','12 Oct 2026','Board of Ibom Air announces changes to the board','Updates to the airline\'s board of directors.'),
            ('news3','5 Oct 2026','Ibom Air signs interline agreement with Etihad Airways','A new interline partnership connects Ibom Air customers to Etihad\'s network.')]
    body = page_hero('News &amp; <em>updates</em>', 'The latest from Ibom Air.', [('About','/about'),('News',None)], img='news1', kicker='Newsroom') + f'''
<section class="block" style="padding-top:56px"><div class="wrap"><div class="news">{''.join(f'<a href="{OFFICIAL}/about/blog/" target="_blank" rel="noopener" class="post rv d{i}"><div class="media">{ph(k)}</div><time>{d}</time><h3>{t}</h3><p>{s}</p><span class="link">Read on ibomair.com <span class="arr">→</span></span></a>' for i,(k,d,t,s) in enumerate(news))}</div></div></section>'''
    page('/about/news.html', 'News', body, cur='about')

    roles = [('Cabin crew','How will you make a difference for our passengers in the friendly skies? Cabin crew play a crucial role in creating memorable journeys.'),('Flight deck crew','Take charge of your career by flying one of our CRJ900 aircraft.'),('Ground services','From check-in to loading and refuelling the aircraft, find your role on our ground crew.'),('Corporate','Make your mark on Ibom Air\'s rise in aviation excellence.')]
    body = page_hero('Increase your career <em>altitude</em>', 'We\'re always looking for people who are passionate about travel, positive and enthusiastic, and proud of what they do.', [('About','/about'),('Careers',None)], img='tail', kicker='Join Ibom Air') + f'''
<section class="block"><div class="wrap">
  <p class="lead" style="max-width:760px">By focusing on safety, service excellence, hospitality, personnel development and innovation, we aim to be the airline of choice, for customers and for employees.</p>
  <div class="grid-2" style="margin-top:40px">{''.join(f'<div class="card rv"><h3 class="h3">{t}</h3><p class="note">{s}</p></div>' for t,s in roles)}</div>
  <div class="card soft" style="margin-top:40px"><span class="kicker"><i></i>How to apply</span><p style="margin-top:12px;color:var(--ink-2)">Send your CV to <a href="mailto:recruitment@ibomair.com" style="color:var(--green);text-decoration:underline">recruitment@ibomair.com</a> only if you meet the role's requirements, with the role in the email subject. Current openings and requirements are listed on <a href="{OFFICIAL}/careers/" style="color:var(--green);text-decoration:underline" target="_blank" rel="noopener">ibomair.com</a>.</p></div>
</div></section>'''
    page('/about/careers.html', 'Careers', body, cur='about')

    body = page_hero('Contact <em>us</em>', 'We\'re here to help, by phone, email or in person.', [('Contact',None)], img='assist', kicker='Get in touch') + f'''
<section class="block" style="padding-top:56px"><div class="wrap">
  <div class="grid-3">
    <div class="card"><span class="ic" style="display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--paper)">{ic('phone')}</span><h3 class="h3" style="font-size:20px;margin:14px 0 6px">Customer service</h3><p class="note" style="margin:0">+234 (0) 700 123 594 266<br>7am to 5pm WAT</p></div>
    <div class="card"><span class="ic" style="display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--paper)">{ic('mail')}</span><h3 class="h3" style="font-size:20px;margin:14px 0 6px">Email</h3><p class="note" style="margin:0">Reservations: reservations@ibomair.com<br>General: info@ibomair.com<br>Ibom Flyer: ibomflyersupport@ibomair.com</p></div>
    <div class="card"><span class="ic" style="display:inline-grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--paper)">{ic('pin')}</span><h3 class="h3" style="font-size:20px;margin:14px 0 6px">Head office</h3><p class="note" style="margin:0">Victor Attah International Airport<br>Uyo, Akwa Ibom</p></div>
  </div>
  <h2 class="h2" style="margin:64px 0 22px">Travel <em>centres</em></h2>
  <div class="grid-3">
    <div class="card soft"><b>Uyo City Travel Centre</b><p class="note">Ground Floor, Akwa Ibom State Secretariat Annex, Udo Udoma Avenue, Uyo<br>5:45am to 7:00pm WAT<br>+234 (0) 814 272 1159 · +234 (0) 708 579 6271</p></div>
    <div class="card soft"><b>Abuja</b><p class="note">Transcorp Hilton, Floor 01, No 1 Aguiyi Ironsi Street, Maitama, Abuja<br>7:00am to 6:00pm WAT</p></div>
    <div class="card soft"><b>Accra</b><p class="note">Kotoka International Airport, Terminal 3<br>Customer service 8:00am to 5:00pm</p></div>
  </div>
  <div class="card soft" style="margin-top:40px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap"><div><b>Have feedback?</b><p class="note" style="margin:4px 0 0">Tell us how we did.</p></div><a class="btn btn-green" href="/feedback">Share feedback</a></div>
</div></section>'''
    page('/contact.html', 'Contact us', body, cur='about')

    body = page_hero('Tell us how we <em>did</em>', 'Your feedback helps us keep the welcome warm.', [('Feedback',None)], img='onboard', kicker='Feedback') + f'''
<section class="block" style="padding-top:56px"><div class="wrap narrow">
  <form class="card demo" data-ok="Thanks for telling us. A real message would reach our customer team within 2 working days. (Sample: nothing was sent.)">
    <b>How was your last flight?</b><div class="chips" style="margin:14px 0 22px" id="rate">{''.join(f'<button type="button" data-v="{i}">{e}</button>' for i,e in enumerate(['Poor','Fair','Good','Great','Excellent']))}</div>
    <div class="form-grid"><div class="fld box"><label>Topic</label><select><option>Booking</option><option>Check-in</option><option>On board</option><option>Baggage</option><option>Ibom Flyer</option><option>Other</option></select></div><div class="fld box"><label>Booking reference (optional)</label><input maxlength="6"></div><div class="fld box full"><label>Your feedback</label><textarea rows="5" style="resize:vertical"></textarea></div></div>
    <p class="note">Demo only. Nothing is sent.</p><button class="btn btn-primary" type="submit" style="margin-top:8px">Send feedback</button></form>
</div></section>
<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('#rate button').forEach(b=>b.onclick=()=>document.querySelectorAll('#rate button').forEach(x=>x.classList.toggle('on',x===b))))</script>'''
    page('/feedback.html', 'Feedback', body, cur='about')

    body = page_hero('This flight has <em>left the gate.</em>', "We couldn't find that page. Let's get you back on course.", [('Page not found',None)], img='sunset', kicker='Error 404', actions='<div class="cine-cta"><a class="btn btn-primary" href="/">Go home</a><a class="btn btn-ghost-w" href="/book">Book a flight</a></div>').replace('class="page-hero cine"','class="page-hero cine tall"',1)
    page('/404.html', 'Page not found', body)
