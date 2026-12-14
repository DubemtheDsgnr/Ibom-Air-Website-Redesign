from tpl import *

FLOWJS = ('/assets/js/flow.js',)
BAND = {'flights':'clouds','passengers':'checkin','seats':'onboard','extras':'baggage','review':'fleet','confirmation':'sunset','trip':'tail','bp':'checkin','account':'flyer'}

def band(title, img, kicker='Book with Ibom Air', sub=''):
    return f'<section class="page-hero cine band">{cine_bg(img)}<div class="wrap"><div class="cine-copy"><span class="kicker light"><i></i>{kicker}</span><h1 class="display" style="font-size:clamp(30px,3.4vw,46px);margin-top:10px">{title}</h1>{f"<p class=lead style=margin-top:6px>{sub}</p>" if sub else ""}</div></div></section>'

def flow_page(path, title, step_body, flow):
    body = band(title, BAND.get(flow,'clouds')) + f'''<section class="paper" style="padding:36px 0 96px"><div class="wrap">
  <ol class="steps" id="steps"></ol>
  <div class="flow"><div>{step_body}</div><aside class="summary" id="summary"></aside></div>
</div></section>'''
    page(path, title, body, cur='book', scripts=FLOWJS, flow=flow)

def build():
    # Book landing
    body = page_hero('Book a <em>flight</em>', 'Search sample schedules across our seven cities, choose a fare, pick seats and add bags, the full booking journey, redesigned.', [('Book',None)], img='fleet', kicker='Book') + f'''
<section class="paper" style="padding:0 0 80px;margin-top:-1px"><div class="wrap">{booking_widget()}</div></section>
<section class="block" style="padding-top:40px"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i></i>How booking works</span><h2 class="h2">Five calm <em>steps</em></h2></div></div>
  <div class="grid-4">{''.join(f'<div class="card rv d{i%3}"><span class="tag">{i+1}</span><h3 class="h3" style="margin:14px 0 8px;font-size:22px">{t}</h3><p class="note" style="margin:0">{d}</p></div>' for i,(t,d) in enumerate([('Choose flights','Compare times and fares across a week at a glance.'),('Add passengers','Names as on ID, plus your Ibom Flyer number to earn stars.'),('Pick seats','Advance seat selection on every flight.'),('Extras & pay','Add bags or priority boarding, then pay your way.')]))}</div>
  <div class="divider"></div>
  <div class="grid-3">
    <a class="card soft" href="/travel-information/baggage"><b>Baggage allowances</b><p class="note">20 kg in Economy and 30 kg in Premium on domestic flights; 23 kg and 32 kg on regional.</p></a>
    <a class="card soft" href="/travel-information/ticket-change-policy"><b>Changing your plans</b><p class="note">Change flights up to 4 hours before departure. Fees and fare differences may apply.</p></a>
    <a class="card soft" href="/faqs"><b>Travelling with children</b><p class="note">Infants are under 2 and fly on an adult's lap; children are 2 to 11. All need photo ID.</p></a>
  </div>
</div></section>'''
    page('/book/index.html', 'Book a flight', body, cur='book')

    flow_page('/book/flights.html', 'Choose flights', f'''
  <div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;margin-bottom:18px">
    <div><h1 class="display" style="font-size:clamp(28px,3vw,38px)" id="legTitle">Choose your departing flight</h1><p class="note" id="legSub" style="margin-top:6px"></p></div>
    <button class="btn btn-line btn-sm" id="editSearch">{ic('search')} Edit search</button>
  </div>
  <div id="editPanel" hidden style="margin-bottom:20px">{booking_widget(notch='var(--paper)')}</div>
  <div class="datebar" id="datebar"></div>
  <div class="callout" style="margin-top:16px">{ic('info')}<span>All flights are direct. Times are local. These schedules and fares are <b>sample data</b> for this concept.</span></div>
  <div id="flights"></div>''', 'flights')

    flow_page('/book/passengers.html', 'Passengers', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:18px">Who's <em>flying?</em></h1>
  <form id="paxForm">
    <div id="paxForms"></div>
    <div class="pax-card"><h3>{ic('mail','')} Contact details</h3><div class="form-grid"><div class="fld box"><label for="email">Email</label><input id="email" type="email" required placeholder="For your e-ticket"></div><div class="fld box"><label for="phone">Mobile number</label><input id="phone" type="tel" required placeholder="+234"></div></div>
    <div class="opt-row"><label class="chk"><input type="checkbox" id="optWa" checked> Send trip updates on <b>WhatsApp</b></label><label class="chk"><input type="checkbox" id="optSms"> Also by <b>SMS</b> (works without data)</label></div>
    <p class="note">Gate changes, delays and check-in reminders. Demo only. Details stay in this browser tab and are never sent.</p></div>
    <div style="display:flex;justify-content:space-between;gap:12px"><a class="btn btn-line" href="/book/flights">← Back</a><button class="btn btn-primary" type="submit">Continue to seats <span class="arr">→</span></button></div>
  </form>''', 'passengers')

    flow_page('/book/seats.html', 'Seats', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:6px">Pick your <em>seats</em></h1>
  <p class="note" style="margin-bottom:18px">Advance seat selection is included. Rows 1 to 3 are Premium Economy.</p>
  <div class="chips" id="legTabs" style="margin-bottom:10px"></div>
  <div class="chips" id="paxTabs" style="margin-bottom:22px"></div>
  <div class="seat-legend"><span><i></i>Available</span><span><i style="background:var(--orange-t);border-color:#F6C39C"></i>Premium</span><span><i style="background:var(--green);border-color:var(--green)"></i>Your seat</span><span><i style="background:var(--sand);border-color:var(--sand)"></i>Taken</span></div>
  <div class="seatmap" id="seatmap"></div>
  <div style="display:flex;justify-content:space-between;gap:12px;margin-top:24px"><a class="btn btn-line" href="/book/passengers">← Back</a><button class="btn btn-primary" id="seatNext">Continue to extras <span class="arr">→</span></button></div>''', 'seats')

    flow_page('/book/extras.html', 'Extras', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:18px">Make it <em>yours</em></h1>
  <div class="extra"><span class="ic">{ic('bag')}</span><div><b>Extra checked bag · 20 kg</b><span id="bagPrice"></span></div><div class="qty"><button id="bagMinus" aria-label="Remove bag">−</button><output id="bagQty">0</output><button id="bagPlus" aria-label="Add bag">+</button></div><span class="price" id="bagTotal">None</span></div>
  <div class="extra"><span class="ic">{ic('priority')}</span><div><b>Priority boarding</b><span>Board early and settle in · ₦5,000 per passenger</span></div><div class="qty"><output id="prioQty">No</output><button id="prioToggle" class="btn btn-line btn-sm" style="width:auto;border-radius:999px;font-size:13px">Toggle</button></div><span class="price" id="prioTotal">None</span></div>
  <div class="extra"><span class="ic">{ic('hand')}</span><div><b>Special assistance</b><span>Free. We'll contact you. Please tell us at least 48 hours before departure.</span></div><label class="chk" style="margin-left:auto"><input type="checkbox" id="assist"> Request</label></div>
  <p class="note">Extra-bag and priority prices are sample prices for this concept.</p>
  <div style="display:flex;justify-content:space-between;gap:12px;margin-top:20px"><a class="btn btn-line" href="/book/seats">← Back</a><button class="btn btn-primary" id="extrasNext">Review &amp; pay <span class="arr">→</span></button></div>''', 'extras')

    flow_page('/book/review.html', 'Review & pay', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:18px">Review &amp; <em>pay</em></h1>
  <div id="reviewLegs"></div>
  <div class="card" style="margin-bottom:14px"><b>Passengers</b><ul id="reviewPax" style="margin:10px 0 0 18px;color:var(--ink-2)"></ul></div>
  <form id="payForm" class="card">
    <b>How would you like to pay?</b>
    <div class="callout warn" style="margin:14px 0">{ic('info')}<span>Payments are <b>switched off</b> in this concept. No card details are asked for and nothing is charged. Choosing a method just completes the demo.</span></div>
    <div class="pay-opts">
      <label class="pay-opt"><input type="radio" name="pm" checked><div><b>Debit or credit card</b><span>Verve, Mastercard, Visa</span></div></label>
      <label class="pay-opt"><input type="radio" name="pm"><div><b>Bank transfer</b><span>Pay into a one-time account number</span></div></label>
      <label class="pay-opt"><input type="radio" name="pm"><div><b>USSD</b><span>Pay from your phone with a bank code</span></div></label>
      <label class="pay-opt"><input type="radio" name="pm"><div><b>Ibom Flyer gold stars</b><span>Redeem stars for eligible fares</span></div></label>
    </div>
    <label class="chk" style="margin:18px 0"><input type="checkbox" id="terms"> I accept the <a href="/travel-information/conditions-of-carriage" style="color:var(--green);text-decoration:underline">conditions of carriage</a> and fare rules.</label>
    <div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><a class="btn btn-line" href="/book/extras">← Back</a><button class="btn btn-primary" type="submit" id="payBtn">Pay</button></div>
    <p class="note" style="text-align:right"><button type="button" class="textlink" id="previewFail" style="text-decoration:underline;font-size:13px">Preview a declined payment</button></p>
  </form>
  <div class="pay-fail" id="payFail" tabindex="-1" role="alert" hidden>
    <div class="pf-ic">{ic('info')}</div>
    <div><h3 class="h3" style="font-size:21px">Your bank declined this payment</h3><p class="note" style="margin:6px 0 14px">Nothing was charged and your seats are held for <b>20 minutes</b>. This often happens when a card’s online limit is too low.</p>
    <ul style="margin:0 0 16px 18px;color:var(--ink-2);font-size:14.5px"><li>Try another card, or pay by <b>bank transfer</b> or <b>USSD</b></li><li>Check with your bank that online payments are switched on</li></ul>
    <div style="display:flex;gap:10px;flex-wrap:wrap"><button type="button" class="btn btn-primary btn-sm" id="retryPay">Try again</button><a class="btn btn-line btn-sm" href="/contact">Get help</a></div></div>
  </div>''', 'review')

    body = band('Booking <em>confirmed</em>', 'sunset', 'Thank you for flying with us') + f'''<section class="paper" style="padding:40px 0 96px"><div class="wrap">
  <div class="confirm-hero"><span class="kicker light"><i></i>Booking confirmed · demo</span><h1 class="h2" style="margin-top:14px">You're going to <em data-route>Lagos</em></h1><p style="opacity:.8;max-width:520px;margin-top:10px">Your e-ticket would be on its way by email and WhatsApp. We’ll remind you when online check-in opens, 24 hours before departure.</p><div class="ref"><small style="opacity:.7">Booking reference</small><b data-ref>6XK2PQ</b></div></div>
  <div class="flow"><div><h2 class="h3" style="margin:6px 0 16px">Your itinerary</h2><div id="tripLegs"></div><div class="card"><b>Passengers</b><ul data-pax style="margin:10px 0 0 18px;color:var(--ink-2)"></ul></div></div>
  <aside class="card" style="position:sticky;top:100px"><b>Total paid (demo)</b><div style="font-size:34px;font-weight:300;letter-spacing:-.03em;color:var(--deep);margin:6px 0 18px" data-total></div><div style="display:grid;gap:10px"><a class="btn btn-green" href="/manage-booking/trip">Manage this booking</a><a class="btn btn-line" href="/check-in">Check in</a><button class="btn btn-line demo-link" data-msg="Calendar export is part of the concept.">{ic('cal')} Add to calendar</button></div></aside></div>
</div></section>'''
    page('/book/confirmation.html', 'Booking confirmed', body, cur='book', scripts=FLOWJS, flow='confirmation')

    # Manage booking
    body = page_hero('Manage your <em>booking</em>', 'Change flights, choose seats, add bags or cancel. Most changes can be made here without calling us.', [('Manage booking',None)], img='tail', kicker='Your booking') + f'''
<section class="block" style="padding-top:56px"><div class="wrap two-col">
  <form class="card" id="manageForm"><h2 class="h3">Find your booking</h2><p class="note" style="margin-bottom:18px">Use the 6-character reference from your confirmation email.</p>
    <div class="form-grid"><div class="fld box"><label>Booking reference</label><input placeholder="e.g. 6XK2PQ" maxlength="6" required></div><div class="fld box"><label>Last name</label><input placeholder="As on your booking" required></div></div>
    <button class="btn btn-primary" style="margin-top:16px" type="submit">Find booking <span class="arr">→</span></button><p class="note">Demo: any reference opens a sample trip.</p></form>
  <div><h3 class="h3" style="font-size:22px;margin-bottom:14px">What you can do</h3><div class="help-list" style="grid-template-columns:1fr">
    {''.join(f'<a href="{u}">{"<span class=ic>"+ic(k)+"</span>"}<div><b>{t}</b><span>{s}</span></div><span class="arr">→</span></a>' for k,t,s,u in [('cal','Change your flight','Up to 4 hours before departure','/travel-information/ticket-change-policy'),('seat','Choose or change seats','Advance seat selection','/manage-booking/trip'),('bag','Add extra baggage','Buy online in 20 kg pieces','/travel-information/baggage'),('refund','Cancel or request a refund','Email reservations@ibomair.com','/travel-information/refund-policy')])}
  </div></div>
</div></section>'''
    page('/manage-booking/index.html', 'Manage booking', body, cur='book')

    body = band('Manage your <em>trip</em>', 'tail', 'Manage booking') + f'''<section class="paper" style="padding:40px 0 96px"><div class="wrap">
  <nav class="crumbs" style="font-size:13px;color:var(--ink-3);margin-bottom:16px"><a href="/manage-booking">Manage booking</a> / Trip</nav>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap"><div><span class="kicker"><i></i>Booking <span data-ref style="margin-left:4px">6XK2PQ</span></span><h1 class="display h1" style="font-size:clamp(34px,4vw,52px);margin-top:10px">Your trip to <em data-route></em></h1></div><span class="tag" style="height:32px;padding:0 14px">Confirmed</span></div>
  <div class="flow"><div><div id="tripLegs" style="margin-top:8px"></div><div class="card"><b>Passengers</b><ul data-pax style="margin:10px 0 0 18px;color:var(--ink-2)"></ul></div>
    <div class="callout" style="margin-top:16px">{ic('info')}<span>For domestic flights, collect a printed boarding pass at the check-in counter, even if you checked in online.</span></div></div>
  <aside class="card" style="position:sticky;top:100px"><b>Manage</b><div style="display:grid;gap:10px;margin-top:14px">
    <a class="btn btn-primary" href="/check-in/boarding-pass">Check in online</a>
    <a class="btn btn-line" href="/book/seats">Change seats</a>
    <a class="btn btn-line" href="/book/extras">Add bags</a>
    <button class="btn btn-line demo-link" data-msg="Flight changes are part of the concept. Changes close 4 hours before departure.">Change flight</button>
    <button class="btn btn-line demo-link" data-msg="Cancellations go through reservations@ibomair.com. A 25% surcharge applies to voluntary refunds.">Cancel booking</button>
  </div></aside></div>
</div></section>'''
    page('/manage-booking/trip.html', 'Your trip', body, cur='book', scripts=FLOWJS, flow='trip')

    # Check-in
    body = page_hero('Check in <em>online</em>', 'Confirm your seat and get your boarding pass from 24 hours before departure.', [('Check-in',None)], img='checkin', kicker='Online check-in') + f'''
<section class="block" style="padding-top:56px"><div class="wrap two-col">
  <form class="card" id="checkinForm"><h2 class="h3">Start check-in</h2><p class="note" style="margin-bottom:18px">You'll need your booking reference or e-ticket number.</p>
    <div class="form-grid"><div class="fld box"><label>Booking reference or ticket number</label><input required placeholder="e.g. 6XK2PQ"></div><div class="fld box"><label>Last name</label><input required placeholder="As on your booking"></div></div>
    <label class="chk" style="margin:16px 0"><input type="checkbox" required> I'm not carrying any <a href="/travel-information/restricted-items" style="color:var(--green);text-decoration:underline">restricted items</a>.</label>
    <button class="btn btn-primary" type="submit">Check in <span class="arr">→</span></button><p class="note">Demo: opens a sample boarding pass.</p></form>
  <div class="card soft"><h3 class="h3" style="font-size:22px">Good to know</h3><ul style="margin:14px 0 0 18px;color:var(--ink-2)">
    <li>Online check-in opens 24 hours before departure.</li><li>It closes 2 hours before domestic flights and 3 hours before international flights.</li><li>You can't check in online once airport check-in has opened.</li><li><b>Domestic flights:</b> print your boarding pass at the check-in counter before boarding.</li><li>Checking bags? Check in online, then drop them at the desk.</li></ul>
    <a class="link" style="margin-top:16px" href="/travel-information/online-check-in">Full check-in guide <span class="arr">→</span></a></div>
</div></section>'''
    page('/check-in/index.html', 'Online check-in', body, cur='book')

    body = band('Ready to <em>board</em>', 'checkin', 'Online check-in') + f'''<section class="paper" style="padding:48px 0 96px"><div class="wrap">
  <div style="text-align:center;margin-bottom:28px"><span class="kicker"><i></i>You're checked in · demo</span><h1 class="display" style="font-size:clamp(30px,3.6vw,46px);margin-top:12px">Your boarding <em>pass</em></h1></div>
  <div class="bp"><div class="bp-top"><img src="/assets/img/logo-light.png" alt="Ibom Air"><span style="font-size:13px;opacity:.8">Economy</span></div>
    <div class="bp-route"><div><b id="bpFrom">QUO</b><span id="bpFromC">Uyo</span></div><svg viewBox="0 0 24 24">{I['plane']}</svg><div style="text-align:right"><b id="bpTo">LOS</b><span id="bpToC">Lagos</span></div></div>
    <div class="bp-grid"><div><small>Passenger</small><b id="bpName" style="font-size:14px">OKON/ADA MS</b></div><div><small>Flight</small><b id="bpFlight">QI 0312</b></div><div><small>Date</small><b id="bpDate" style="font-size:14px"></b></div><div><small>Boarding</small><b id="bpBoard">09:05</b></div><div><small>Departs</small><b id="bpDep">09:35</b></div><div><small>Seat</small><b id="bpSeat">7A</b></div></div>
    <div class="bp-cut"></div><div class="qr" aria-label="Sample code"></div><p style="text-align:center;font-size:13px;color:var(--ink-3);padding:0 26px 26px">Booking <b id="bpRef" style="color:var(--deep)">6XK2PQ</b> · Not valid for travel · concept sample</p></div>
  <div class="callout" style="max-width:640px;margin:28px auto 0">{ic('check')}<span><b>Saved for offline.</b> Once opened, this boarding pass stays on this device, even without data.</span></div>
  <div class="callout warn" style="max-width:640px;margin:14px auto 0">{ic('info')}<span>Flying domestically? You still need a printed boarding pass from the check-in counter before you board.</span></div>
  <div style="display:flex;gap:10px;justify-content:center;margin-top:22px;flex-wrap:wrap"><button class="btn btn-green demo-link" data-msg="Wallet passes are part of the concept.">Add to wallet</button><button class="btn btn-line" onclick="window.print()">Print</button><a class="btn btn-line" href="/manage-booking/trip">Back to trip</a></div>
</div></section>'''
    page('/check-in/boarding-pass.html', 'Boarding pass', body, cur='book', scripts=FLOWJS, flow='bp')

    # Flight status
    body = page_hero('Flight <em>status</em>', 'Today\'s departures and arrivals across the network.', [('Flight status',None)], img='sunset', kicker='Live board') + f'''
<section class="block" style="padding-top:48px"><div class="wrap">
  <form id="statusForm" class="card status-form">
    <div class="fld box"><label>From</label><select name="from" data-cities="QUO"></select></div>
    <div class="fld box"><label>To</label><select name="to"><option value="">All destinations</option>{''.join(f'<option value="{d[2]}">{d[1]} ({d[2]})</option>' for d in DEST)}</select></div>
    <button class="btn btn-primary" type="submit" style="height:66px">Check status</button></form>
  <h2 class="h3" id="statusTitle" style="margin-bottom:14px"></h2><div id="statusList"></div>
  <p class="note">Sample statuses generated for this concept, not live flight data.</p>
</div></section>'''
    page('/flight-status.html', 'Flight status', body, cur='book', scripts=FLOWJS, flow='status')

    # ---------- Ibom Flyer member portal (sample) ----------
    NAV = [('overview','Overview','globe',''),('trips','My trips','plane','2'),('stars','Gold stars','star',''),('tier','Tier & benefits','shield',''),
           ('redeem','Redeem','book',''),('profile','Profile','user',''),('prefs','Preferences','bag',''),('help','Help & support','q','')]
    side = ''.join(f'<a href="#{k}" class="pn-link" data-sec="{k}">{ic(i)}<span>{t}</span>{f"<em>{b}</em>" if b else ""}</a>' for k,t,i,b in NAV)
    acts = [('5 Dec 2026','QUO → LOS','QI 0312 · Economy Flex','+1,850','earn'),('28 Nov 2026','LOS → QUO','QI 0315 · Economy Flex','+1,850','earn'),
            ('14 Nov 2026','Date change','Booking K7QX2M','−3,000','spend'),('2 Nov 2026','QUO → ABV','QI 0322 · Premium Economy','+2,100','earn'),
            ('19 Oct 2026','Patronage bonus','10th flight this year','+1,000','earn'),('30 Sep 2026','ABV → QUO','QI 0323 · Economy Discount','+1,400','earn'),
            ('12 Sep 2026','Cabin upgrade','QUO → ACC','−10,000','spend'),('12 Sep 2026','QUO → ACC','QI 0360 · Economy Flex','+2,600','earn')]
    rows = ''.join(f'<tr data-k="{k}"><td class="muted">{d}</td><td><b>{t}</b><small>{s}</small></td><td class="num {"ok-c" if k=="earn" else "no-c"}">{v}</td></tr>' for d,t,s,v,k in acts)
    def trip(img, a, b, when, no, tag, extra=''):
        return f'''<article class="pt-trip">{ph(img,'pt-trip-img')}<div class="pt-trip-body"><div class="pt-route"><b>{a}</b><span class="pt-line">{ic('plane')}</span><b>{b}</b></div>
<p class="muted">{when}</p><p class="small">{no}</p><div class="pt-trip-foot"><span class="pt-tag">{tag}</span>{extra}</div></div></article>'''
    rewards = [('lagos','One-way Economy','Anywhere we fly in Nigeria',18000),('accra','One-way to Accra','Economy, international',24000),
               ('onboard','Cabin upgrade','Economy to Premium Economy',10000),('abuja','One-way Premium Economy','Anywhere we fly in Nigeria',28000),
               ('baggage','Extra 10 kg bag','On any domestic flight',3000),('checkin','Date change','Waive the change fee',3000)]
    bal = 21400
    rw = ''.join(f'''<article class="pt-reward">{ph(img,'pt-reward-img')}<div><b>{t}</b><p class="muted">{s}</p>
<div class="pt-reward-foot"><span class="tnum"><b>{n:,}</b> stars</span>{'<button class="btn btn-primary btn-sm demo-link" data-msg="Redemption is part of the concept. Nothing is booked.">Redeem</button>' if n<=bal else f'<span class="pt-need">{n-bal:,} more</span>'}</div></div></article>''' for img,t,s,n in rewards)
    def tog(id_, label, sub, on=True):
        return f'<label class="pt-toggle"><span><b>{label}</b><small>{sub}</small></span><input type="checkbox" id="{id_}"{" checked" if on else ""}><i aria-hidden="true"></i></label>'
    def field(label, value):
        return f'<div class="pt-field"><span>{label}</span><b>{value}</b></div>'
    tiers = [('Green Flyer','0','Every member starts here','',['Earn gold stars on every flight','Spend stars on flights & extras','Member-only offers']),
             ('Orange Flyer','25,000','Priority on the ground','orange',['Everything in Green','Priority check-in & boarding','15% bonus gold stars','Extra 5 kg baggage']),
             ('Top Flyer','40,000','Our most valued flyers','top',['Everything in Orange','Complimentary upgrades when available','25% bonus gold stars','Extra 10 kg baggage'])]
    tier_html = ''.join(f'''<div class="pt-tier{' now' if i==0 else ''}"><div class="member-card {c}" style="transform:none;max-width:none"><img src="/assets/img/logo-light.png" alt=""><div class="row"><div>Tier<b>{n}</b></div><div style="text-align:right">From<b>{f} stars</b></div></div></div>
<p class="pt-tier-sub">{'<span class="pt-tag">Your tier</span> ' if i==0 else ''}{s}</p><ul class="pt-list">{''.join(f'<li class="{"" if i==0 else "lock"}">{ic("check")}{x}</li>' for x in L)}</ul></div>''' for i,(n,f,s,c,L) in enumerate(tiers))

    body = f'''<section class="portal"><div class="portal-in">
<aside class="pn" aria-label="Account">
  <div class="pn-me"><span class="pn-av" aria-hidden="true">AO</span><div><b>Ada Okon</b><small>QI 0042 7719</small></div></div>
  <div class="pn-tier"><span>Green Flyer</span><b class="tnum">21,400 <small>stars</small></b></div>
  <nav class="pn-nav">{side}</nav>
  <div class="pn-foot"><a href="/account/login" class="pn-link">{ic('left')}<span>Sign out</span></a>
  <p class="pn-note">{ic('info')}<span>Sample account for this concept. Nothing here is real or stored.</span></p></div>
</aside>
<main class="pm" id="main-portal">

<section class="pm-sec" id="sec-overview" data-sec="overview">
  <header class="pm-head"><div><span class="kicker"><i></i><span id="ptGreet">Welcome back</span></span><h1 class="display">Ada <em>Okon</em></h1></div>
  <div class="pm-actions"><a class="btn btn-line btn-sm" href="/check-in">Check in</a><a class="btn btn-primary btn-sm" href="/book">Book a flight</a></div></header>
  <div class="pm-kpis">
    <div class="pm-kpi"><span>Gold stars to spend</span><b class="tnum" data-count="21400">21,400</b><small>≈ one Economy flight + extras</small></div>
    <div class="pm-kpi"><span>Tier stars this year</span><b class="tnum" data-count="19250">19,250</b><div class="progress"><i data-w="77"></i></div><small><b style="color:var(--orange-d)">5,750</b> to Orange Flyer</small></div>
    <div class="pm-kpi"><span>Flights this year</span><b class="tnum" data-count="11">11</b><small>Uyo ↔ Lagos is your top route</small></div>
    <div class="pm-kpi warn"><span>Expiring soon</span><b class="tnum" data-count="1200">1,200</b><small>on 31 Mar 2027. Spend or fly to keep them</small></div>
  </div>
  <div class="pm-grid">
    <div class="pm-card span2"><div class="pm-card-h"><h2>Next trip</h2><a href="#trips" class="pm-more">All trips →</a></div>
      <div class="pt-next">{ph('lagos','pt-next-img')}<div class="pt-next-body"><span class="pt-tag ok" id="ptDeparts">Upcoming</span>
        <div class="pt-route big"><div><b>QUO</b><small>Uyo</small></div><span class="pt-line">{ic('plane')}<small>1h 05m</small></span><div style="text-align:right"><b>LOS</b><small>Lagos</small></div></div>
        <div class="pt-facts"><div><span>Date</span><b>Sat 19 Dec</b></div><div><span>Departs</span><b>07:15</b></div><div><span>Flight</span><b>QI 0312</b></div><div><span>Seat</span><b>4A</b></div></div>
        <div class="pt-btns"><a class="btn btn-primary btn-sm" href="/manage-booking">Manage booking</a><a class="btn btn-line btn-sm" href="/flight-status">Flight status</a></div></div></div></div>
    <div class="pm-card"><div class="pm-card-h"><h2>Digital card</h2></div>
      <div class="member-card" style="transform:none;max-width:none;justify-self:stretch"><img src="/assets/img/logo-light.png" alt=""><div class="num">QI 0042 7719</div><div class="row"><div>Member<b>Ada Okon</b></div><div style="text-align:right">Tier<b>Green Flyer</b></div></div></div>
      <p class="small muted" style="margin-top:14px">Show this at check-in and boarding to collect stars.</p></div>
    <div class="pm-card pm-tip">{ph('accra','pm-tip-img')}<div><span class="pt-tag">Within reach</span><h3>Fly to <em>Accra</em> on stars</h3><p class="small">You need 2,600 more gold stars, about one return trip between Uyo and Lagos.</p><a href="#redeem" class="pm-more">See rewards →</a></div></div>
    <div class="pm-card span2"><div class="pm-card-h"><h2>Recent activity</h2><a href="#stars" class="pm-more">Full statement →</a></div><table class="pt-table"><tbody>{''.join(rows.split('</tr>')[i]+'</tr>' for i in range(4))}</tbody></table></div>
  </div>
</section>

<section class="pm-sec" id="sec-trips" data-sec="trips" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>Your journeys</span><h1 class="display">My <em>trips</em></h1></div><div class="pm-actions"><a class="btn btn-line btn-sm" href="/manage-booking">Add a booking</a></div></header>
  <h2 class="pm-sub">Upcoming</h2>
  <div class="pt-trips">{trip('lagos','QUO','LOS','Sat 19 Dec 2026 · 07:15 → 08:20','QI 0312 · Economy Flex · Seat 4A','Booking K7QX2M','<a class="pm-more" href="/manage-booking">Manage →</a>')}
  {trip('uyo','LOS','QUO','Mon 4 Jan 2027 · 17:45 → 18:50','QI 0315 · Economy Flex · Seat 4A','Booking K7QX2M','<a class="pm-more" href="/manage-booking">Manage →</a>')}</div>
  <h2 class="pm-sub">Past</h2>
  <div class="pt-trips past">{trip('abuja','QUO','ABV','Mon 2 Nov 2026','QI 0322 · Premium Economy','+2,100 stars')}{trip('accra','QUO','ACC','Sat 12 Sep 2026','QI 0360 · Premium Economy (upgrade)','+2,600 stars')}{trip('calabar','QUO','CBQ','Fri 14 Aug 2026','QI 0380 · Economy Discount','+900 stars')}</div>
  <p class="small muted">Missing a flight? <a class="pm-more demo-link" href="#" data-msg="Claiming missing stars is part of the concept.">Claim missing stars</a> up to 6 months after you fly.</p>
</section>

<section class="pm-sec" id="sec-stars" data-sec="stars" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>Statement</span><h1 class="display">Gold <em>stars</em></h1></div></header>
  <div class="pm-kpis three"><div class="pm-kpi"><span>Balance</span><b class="tnum">21,400</b><small>Includes 9,850 carried over from 2025</small></div><div class="pm-kpi"><span>Earned in 2026</span><b class="tnum ok-c">+24,550</b></div><div class="pm-kpi"><span>Spent in 2026</span><b class="tnum no-c">−13,000</b></div></div>
  <div class="pm-card"><div class="pm-card-h"><h2>Activity</h2><div class="chips" id="ptFilter" role="group" aria-label="Filter activity"><button class="on" data-f="all">All</button><button data-f="earn">Earned</button><button data-f="spend">Spent</button></div></div>
  <table class="pt-table" id="ptStatement"><tbody>{rows}</tbody></table></div>
</section>

<section class="pm-sec" id="sec-tier" data-sec="tier" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>Status</span><h1 class="display">Tier &amp; <em>benefits</em></h1></div></header>
  <div class="pm-card"><div class="pt-ladder"><div class="pt-ladder-bar"><i data-w="48"></i><span class="pt-you" style="left:48%">You · 19,250</span></div><div class="pt-ladder-lbl"><span style="left:0">Green<em> · 0</em></span><span style="left:62.5%">Orange<em> · 25,000</em></span><span style="right:0">Top<em> · 40,000</em></span></div></div>
  <p class="small muted" style="margin-top:22px">Tier stars count flights from 1 January to 31 December. Your tier is kept until the end of next year.</p></div>
  <div class="pt-tiers">{tier_html}</div>
</section>

<section class="pm-sec" id="sec-redeem" data-sec="redeem" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>21,400 stars to spend</span><h1 class="display">Spend your <em>stars</em></h1></div></header>
  <div class="pt-rewards">{rw}</div>
  <p class="small muted">Taxes and charges are paid separately. Star prices here are samples for this concept. The <a class="pm-more" href="/ibom-flyer">Ibom Flyer page</a> has the published tables.</p>
</section>

<section class="pm-sec" id="sec-profile" data-sec="profile" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>About you</span><h1 class="display">Your <em>profile</em></h1></div><div class="pm-actions"><button class="btn btn-line btn-sm demo-link" data-msg="Editing is part of the concept. This sample profile can't change.">Edit profile</button></div></header>
  <div class="pm-grid two">
    <div class="pm-card"><div class="pm-card-h"><h2>Personal details</h2></div>{field('Name','Ada Okon')}{field('Email','a••••@example.com')}{field('Mobile','+234 ••• ••• 4417')}{field('Member since','March 2021')}</div>
    <div class="pm-card"><div class="pm-card-h"><h2>Travel preferences</h2></div>{field('Home airport','Uyo (QUO)')}{field('Seat','Window, front of cabin')}{field('Meal','No preference')}{field('Special assistance','None')}</div>
  </div>
  <div class="callout" style="margin-top:20px">{ic('shield')}<span>Travel documents and payment cards aren't stored in this concept. On a real account they'd be added in a secure, separate step.</span></div>
</section>

<section class="pm-sec" id="sec-prefs" data-sec="prefs" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>How we reach you</span><h1 class="display"><em>Preferences</em></h1></div></header>
  <div class="pm-grid two">
    <div class="pm-card"><div class="pm-card-h"><h2>Trip updates</h2></div>{tog('pWa','WhatsApp','Gate changes, delays and boarding passes')}{tog('pSms','SMS','For when data is patchy')}{tog('pMail','Email','Receipts and itineraries')}</div>
    <div class="pm-card"><div class="pm-card-h"><h2>Offers &amp; app</h2></div>{tog('pOff','Member offers','Fare sales and bonus-star promotions',False)}{tog('pNews','Fulcrum & news','A monthly round-up',False)}{tog('pLite','Data saver','Lighter photos and no motion',False)}</div>
  </div>
  <p class="small muted">Switches here are for show. Nothing is saved, except Data saver, which works across this site.</p>
</section>

<section class="pm-sec" id="sec-help" data-sec="help" hidden>
  <header class="pm-head"><div><span class="kicker"><i></i>We're here</span><h1 class="display">Help &amp; <em>support</em></h1></div></header>
  <div class="pm-grid three">
    <a class="pm-card pm-link" href="/faqs">{ic('q')}<b>Ibom Flyer FAQs</b><span class="small muted">Earning, tiers and redeeming</span></a>
    <a class="pm-card pm-link" href="/contact">{ic('phone')}<b>Contact us</b><span class="small muted">Call, email or visit a sales office</span></a>
    <a class="pm-card pm-link" href="/ibom-flyer/terms">{ic('doc')}<b>Programme terms</b><span class="small muted">The rules, in plain words</span></a>
  </div>
</section>

</main></div></section>'''
    page('/ibom-flyer/account.html', 'My Ibom Flyer (sample)', body, cur='flyer', scripts=FLOWJS, flow='account', bodycls='portal-page')
