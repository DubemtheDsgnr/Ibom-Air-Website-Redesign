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
    body = page_hero('Book a <em>flight</em>', 'Search sample schedules across our seven cities, choose a fare, pick seats and add bags — the full booking journey, redesigned.', [('Book',None)], img='fleet', kicker='Book') + f'''
<section class="paper" style="padding:0 0 80px;margin-top:-1px"><div class="wrap">{booking_widget()}</div></section>
<section class="block" style="padding-top:40px"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i></i>How booking works</span><h2 class="h2">Five calm <em>steps</em></h2></div></div>
  <div class="grid-4">{''.join(f'<div class="card rv d{i%3}"><span class="tag">{i+1}</span><h3 class="h3" style="margin:14px 0 8px;font-size:22px">{t}</h3><p class="note" style="margin:0">{d}</p></div>' for i,(t,d) in enumerate([('Choose flights','Compare times and fares across a week at a glance.'),('Add passengers','Names as on ID, plus your Ibom Flyer number to earn stars.'),('Pick seats','Advance seat selection on every flight.'),('Extras & pay','Add bags or priority boarding, then pay your way.')]))}</div>
  <div class="divider"></div>
  <div class="grid-3">
    <a class="card soft" href="/travel-information/baggage"><b>Baggage allowances</b><p class="note">20 kg in Economy and 30 kg in Premium on domestic flights; 23 kg and 32 kg on regional.</p></a>
    <a class="card soft" href="/travel-information/ticket-change-policy"><b>Changing your plans</b><p class="note">Change flights up to 4 hours before departure. Fees and fare differences may apply.</p></a>
    <a class="card soft" href="/faqs"><b>Travelling with children</b><p class="note">Infants are under 2 and fly on an adult's lap; children are 2–11. All need photo ID.</p></a>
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
    <p class="note">Gate changes, delays and check-in reminders. Demo only — details stay in this browser tab and are never sent.</p></div>
    <div style="display:flex;justify-content:space-between;gap:12px"><a class="btn btn-line" href="/book/flights">← Back</a><button class="btn btn-primary" type="submit">Continue to seats <span class="arr">→</span></button></div>
  </form>''', 'passengers')

    flow_page('/book/seats.html', 'Seats', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:6px">Pick your <em>seats</em></h1>
  <p class="note" style="margin-bottom:18px">Advance seat selection is included. Rows 1–3 are Premium Economy.</p>
  <div class="chips" id="legTabs" style="margin-bottom:10px"></div>
  <div class="chips" id="paxTabs" style="margin-bottom:22px"></div>
  <div class="seat-legend"><span><i></i>Available</span><span><i style="background:var(--orange-t);border-color:#F6C39C"></i>Premium</span><span><i style="background:var(--green);border-color:var(--green)"></i>Your seat</span><span><i style="background:var(--sand);border-color:var(--sand)"></i>Taken</span></div>
  <div class="seatmap" id="seatmap"></div>
  <div style="display:flex;justify-content:space-between;gap:12px;margin-top:24px"><a class="btn btn-line" href="/book/passengers">← Back</a><button class="btn btn-primary" id="seatNext">Continue to extras <span class="arr">→</span></button></div>''', 'seats')

    flow_page('/book/extras.html', 'Extras', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:18px">Make it <em>yours</em></h1>
  <div class="extra"><span class="ic">{ic('bag')}</span><div><b>Extra checked bag · 20 kg</b><span id="bagPrice"></span></div><div class="qty"><button id="bagMinus" aria-label="Remove bag">−</button><output id="bagQty">0</output><button id="bagPlus" aria-label="Add bag">+</button></div><span class="price" id="bagTotal">—</span></div>
  <div class="extra"><span class="ic">{ic('priority')}</span><div><b>Priority boarding</b><span>Board early and settle in · ₦5,000 per passenger</span></div><div class="qty"><output id="prioQty">No</output><button id="prioToggle" class="btn btn-line btn-sm" style="width:auto;border-radius:999px;font-size:13px">Toggle</button></div><span class="price" id="prioTotal">—</span></div>
  <div class="extra"><span class="ic">{ic('hand')}</span><div><b>Special assistance</b><span>Free. We'll contact you — please tell us at least 48 hours before departure.</span></div><label class="chk" style="margin-left:auto"><input type="checkbox" id="assist"> Request</label></div>
  <p class="note">Extra-bag and priority prices are sample prices for this concept.</p>
  <div style="display:flex;justify-content:space-between;gap:12px;margin-top:20px"><a class="btn btn-line" href="/book/seats">← Back</a><button class="btn btn-primary" id="extrasNext">Review &amp; pay <span class="arr">→</span></button></div>''', 'extras')

    flow_page('/book/review.html', 'Review & pay', f'''
  <h1 class="display" style="font-size:clamp(28px,3vw,38px);margin-bottom:18px">Review &amp; <em>pay</em></h1>
  <div id="reviewLegs"></div>
  <div class="card" style="margin-bottom:14px"><b>Passengers</b><ul id="reviewPax" style="margin:10px 0 0 18px;color:var(--ink-2)"></ul></div>
  <form id="payForm" class="card">
    <b>How would you like to pay?</b>
    <div class="callout warn" style="margin:14px 0">{ic('info')}<span>Payments are <b>switched off</b> in this concept. No card details are asked for and nothing is charged — choosing a method just completes the demo.</span></div>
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
    body = page_hero('Manage your <em>booking</em>', 'Change flights, choose seats, add bags or cancel — most changes can be made here without calling us.', [('Manage booking',None)], img='tail', kicker='Your booking') + f'''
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
    <div class="bp-cut"></div><div class="qr" aria-label="Sample code"></div><p style="text-align:center;font-size:13px;color:var(--ink-3);padding:0 26px 26px">Booking <b id="bpRef" style="color:var(--deep)">6XK2PQ</b> · Not valid for travel — concept sample</p></div>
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
  <p class="note">Sample statuses generated for this concept — not live flight data.</p>
</div></section>'''
    page('/flight-status.html', 'Flight status', body, cur='book', scripts=FLOWJS, flow='status')

    # Flyer account (sample)
    acts = [('5 Dec 2026','QUO → LOS · QI 0312','+1,850'),('28 Nov 2026','LOS → QUO · QI 0315','+1,850'),('14 Nov 2026','Date change','−3,000'),('2 Nov 2026','QUO → ABV · QI 0322','+2,100'),('19 Oct 2026','Patronage bonus','+1,000')]
    body = band('My Ibom <em>Flyer</em>', 'flyer', 'Member account · sample') + f'''<section class="paper" style="padding:44px 0 96px"><div class="wrap">
  <div class="callout warn" style="margin-bottom:24px">{ic('info')}<span>This is a <b>sample member account</b> to show the redesigned experience. There's no real log-in on this concept site.</span></div>
  <div class="dash-top">
    <div class="card"><span class="kicker"><i></i>Welcome back</span><h1 class="display" style="font-size:clamp(32px,3.6vw,46px);margin:12px 0 4px">Ada <em>Okon</em></h1><p class="note" style="margin:0">Member QI 0042 7719 · Green Flyer</p>
      <div class="grid-2" style="margin-top:26px"><div class="stat"><b class="tnum">21,400</b><span>Gold stars to spend</span></div><div class="stat"><b class="tnum">19,250</b><span>Tier stars this year</span></div></div>
      <div style="margin-top:26px"><div style="display:flex;justify-content:space-between;font-size:13px;color:var(--ink-3);margin-bottom:8px"><span>Green</span><span>5,750 to <b style="color:var(--orange-d)">Orange</b> (25,000)</span></div><div class="progress"><i></i></div></div></div>
    <div class="member-card" style="transform:none;justify-self:stretch;max-width:none"><img src="/assets/img/logo-light.png" alt=""><div class="num">QI 0042 7719</div><div class="row"><div>Member<b>Ada Okon</b></div><div style="text-align:right">Tier<b>Green Flyer</b></div></div></div>
  </div>
  <div class="grid-2" style="margin-top:24px;align-items:start">
    <div class="card"><h2 class="h3" style="font-size:22px;margin-bottom:10px">Recent activity</h2><table class="table"><tbody>{''.join(f'<tr><td>{d}</td><td><b>{t}</b></td><td class="num {"ok-c" if s.startswith("+") else "no-c"}">{s}</td></tr>' for d,t,s in acts)}</tbody></table></div>
    <div class="card"><h2 class="h3" style="font-size:22px;margin-bottom:10px">Spend your stars</h2><p class="note" style="margin-top:0">Domestic rewards</p><table class="table"><tbody>
      {''.join(f'<tr><td><b>{t}</b></td><td class="num">{n}</td><td class="num"><button class="btn btn-line btn-sm demo-link" data-msg="Redemption is part of the concept.">Redeem</button></td></tr>' for t,n in [('One-way Economy ticket','18,000'),('One-way Premium Economy','28,000'),('Cabin upgrade','10,000'),('Date change','3,000'),('No-show','3,000')])}
    </tbody></table></div>
  </div>
</div></section>'''
    page('/ibom-flyer/account.html', 'My Ibom Flyer (sample)', body, cur='flyer', scripts=FLOWJS, flow='account')
