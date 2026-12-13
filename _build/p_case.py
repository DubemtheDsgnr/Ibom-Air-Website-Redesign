from tpl import *

def build():
    findings = [
      ('Broken content','Every destination page on ibomair.com opens with the text “Error: Contact form not found” above the city guide.'),
      ('Conflicting rules','The homepage asks for 72 hours’ notice for special assistance; the assistance page says 48. Check-in timings also differ between the baggage and online check-in pages.'),
      ('Dated proof points','On-time performance — one of the airline’s strongest stories — was last published for November 2025.'),
      ('Dense loyalty content','Ibom Flyer’s tiers, earning and spending rules are presented as long runs of text, hard to compare on a phone.'),
      ('Low-resolution imagery','City photos are 570 px wide, so they can’t carry large, immersive layouts.'),
    ]
    principles = [
      ('Warm, then calm','Inspire on the pages people dream on — home, destinations, stories. Stay out of the way on pages people work on — booking, policies, account.'),
      ('Mobile and low-data first','Most travellers book on phones over costly, patchy data. Images are resized and lazy-loaded, motion switches off in data-saver mode, and the boarding pass works offline.'),
      ('Local by default','Naira first. USSD and bank transfer beside cards. Trip updates on WhatsApp and SMS, not just email.'),
      ('Every rule, in plain words','Policies are rewritten as scannable summaries — tables, key numbers, short lists — with a link to the official wording.'),
    ]
    decisions = [
      ('The boarding pass','Search lives on a boarding-pass card: the form is the pass, the stub holds the action. The same perforations and notches return on destination tickets, trip summaries and the boarding pass itself.','bp'),
      ('The aircraft window','Photos sit in window frames — a quiet signature that only an airline can own.','win'),
      ('Travellers, honestly','Adults, children and infants are counted separately, with the real rules built in: up to nine travellers, one infant per adult, child and infant prices shown in the total.','pax'),
      ('Designing for failure','A declined payment explains what happened, confirms nothing was charged, holds the seats and offers transfer or USSD instead of a dead end.','fail'),
      ('One type family','Inter only. Light for display with an italic accent word for warmth; semibold for interface. Colours are sampled from the logo: orange #F17012 and green #005337.','type'),
      ('Motion with a purpose','Cinematic, slowly moving photography on inspiration pages; still headers on practical ones; none at all with reduced motion or data saver.','motion'),
    ]
    body = page_hero('Designing an airline that feels like <em>home</em>', 'A concept redesign of Ibom Air’s website and booking product — the thinking behind it.', [('Case study',None)], img='fleet', kicker='Design case study', actions='<div class="cine-cta"><a class="btn btn-primary" href="/">See the site</a><a class="btn btn-ghost-w" href="https://github.com/DubemtheDsgnr/Ibom-Air-Website-Redesign" target="_blank" rel="noopener">View the code</a></div>').replace('class="page-hero cine"','class="page-hero cine tall"',1) + f'''
<section class="block"><div class="wrap">
  <div class="cs-meta">
    <div><small>Role</small><b>Product &amp; visual design, front-end build</b></div>
    <div><small>Scope</small><b>Website, booking flow, check-in, loyalty, content</b></div>
    <div><small>Output</small><b>58 pages, design system, brand film</b></div>
    <div><small>Status</small><b>Unofficial concept · not affiliated</b></div>
  </div>
</div></section>

<section class="block paper"><div class="wrap two-col">
  <div><span class="kicker"><i></i>The brief</span><h2 class="h2" style="margin:14px 0 18px">A home-grown airline with a <em>world-class</em> reputation — and a website that hadn’t caught up.</h2></div>
  <div class="prose"><p>Ibom Air is known for punctuality and service. The goal was a site that feels as reliable as the airline: easy to book on a phone, honest about the rules, and proud of where it comes from.</p><p>I rebuilt every page of ibomair.com — destinations, travel information, policies, Ibom Flyer and corporate — and designed the booking product end to end: search, fares, passengers, seats, extras, payment, confirmation, manage booking, check-in and flight status.</p></div>
</div></section>

<section class="block"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i></i>01 · Audit</span><h2 class="h2">What I found on the <em>current site</em></h2></div><p>Observed on ibomair.com while gathering content for the redesign.</p></div>
  <div class="cs-list">{''.join(f'<div class="cs-item rv"><span>{i+1:02d}</span><div><b>{t}</b><p>{d}</p></div></div>' for i,(t,d) in enumerate(findings))}</div>
</div></section>

<section class="block story"><div class="wrap">
  <div class="sec-head"><div><span class="kicker light"><i></i>02 · Principles</span><h2 class="h2">Four rules for <em>every screen</em></h2></div></div>
  <div class="grid-2">{''.join(f'<div class="cs-pr rv"><b>{t}</b><p>{d}</p></div>' for t,d in principles)}</div>
</div></section>

<section class="block"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i></i>03 · Decisions</span><h2 class="h2">The choices that <em>shape it</em></h2></div></div>
  <div class="grid-3">{''.join(f'<div class="card rv cs-dec"><div class="cs-vis cs-{k}"></div><h3 class="h3" style="font-size:21px;margin:18px 0 8px">{t}</h3><p class="note" style="margin:0">{d}</p></div>' for t,d,k in decisions)}</div>
</div></section>

<section class="block paper"><div class="wrap two-col">
  <div><span class="kicker"><i></i>04 · Accessibility</span><h2 class="h2" style="margin-top:14px">Built to be <em>used by everyone</em></h2></div>
  <ul class="pw-rules" style="font-size:16px;gap:12px">{''.join(f'<li>{ic("check")}{x}</li>' for x in ['Visible focus states and a skip-to-content link','Keyboard-operable mega menu (Enter, Arrow Down, Escape)','A pause control on the moving homepage','Seat map buttons announce seat, cabin and status to screen readers','White text on darkened overlays for contrast','Motion respects “reduce motion” and data-saver settings'])}</ul>
</div></section>

<section class="block"><div class="wrap two-col">
  <div><span class="kicker"><i></i>05 · Next</span><h2 class="h2" style="margin-top:14px">What would take it <em>further</em></h2></div>
  <div class="prose"><ul>
    <li><strong>Usability testing</strong> with five travellers who fly Ibom Air — planned, not yet run.</li>
    <li><strong>Original photography and film</strong> of the crew, cabins and cities, to replace low-resolution images.</li>
    <li><strong>Real fares and schedules</strong>, replacing the sample data in the booking product.</li>
    <li><strong>Performance budget</strong>: measure on a mid-range Android over 3G and hold every page to it.</li>
  </ul><p class="note">Logo, photography and policy content © Ibom Air. This concept is unofficial and not affiliated with the airline.</p></div>
</div></section>'''
    page('/case-study.html', 'Case study', body, cur='about', desc='Design case study: an unofficial concept redesign of Ibom Air.')

    body = page_hero('You’re <em>offline</em>', 'This page isn’t saved on your device. Your boarding pass is, if you’ve opened it before.', [('Offline',None)], img='clouds', kicker='No connection', actions='<div class="cine-cta"><a class="btn btn-primary" href="/check-in/boarding-pass">Open my boarding pass</a></div>')
    page('/offline.html', 'Offline', body)
