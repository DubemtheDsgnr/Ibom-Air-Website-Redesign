/* Ibom Air: working features that used to be placeholders.
   Everything stays on this device. Nothing is sent, charged or booked. */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const say=m=>window.toast&&window.toast(m);
const t=k=>window.IBOM_I18N?window.IBOM_I18N.t(k):k;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const booking=()=>{try{return JSON.parse(sessionStorage.getItem('ibomair-concept-booking'))}catch(e){return null}};
const CITY={QUO:'Uyo',LOS:'Lagos',ABV:'Abuja',ACC:'Accra',CBQ:'Calabar',ENU:'Enugu',PHC:'Port Harcourt'};

/* ---------- small modal helper ---------- */
function modal(html,{onOpen}={}){
  const m=document.createElement('div');m.className='fx-modal';m.innerHTML=`<div class="fx-scrim" data-fx-close></div><div class="fx-box" role="dialog" aria-modal="true">${html}</div>`;
  const back=document.activeElement;document.body.appendChild(m);document.body.style.overflow='hidden';
  const close=()=>{m.remove();document.body.style.overflow='';back&&back.focus&&back.focus();document.removeEventListener('keydown',k)};
  const k=e=>{if(e.key==='Escape')close()};document.addEventListener('keydown',k);
  m.addEventListener('click',e=>{if(e.target.closest('[data-fx-close]'))close()});
  const f=m.querySelector('input,select,textarea,button:not([data-fx-close])');f&&f.focus();
  onOpen&&onOpen(m,close);return {el:m,close};
}

/* ---------- blog: share & copy link ---------- */
$$('[data-share]').forEach(b=>{
  const url=location.href.split('#')[0],title=document.title.split(' · ')[0];
  if(b.dataset.share==='wa')b.href='https://wa.me/?text='+encodeURIComponent(title+' '+url);
  if(b.dataset.share==='x')b.href='https://x.com/intent/post?text='+encodeURIComponent(title)+'&url='+encodeURIComponent(url);
  if(b.dataset.share==='copy')b.addEventListener('click',async()=>{
    try{if(navigator.share&&matchMedia('(pointer:coarse)').matches){await navigator.share({title,url});return}
      await navigator.clipboard.writeText(url);say(t('Link copied'))}catch(e){prompt('Copy this link',url)}});
});

/* ---------- booking widget: promo code ---------- */
$$('[data-promo-open]').forEach(b=>{const row=b.closest('form').querySelector('.promo-row');
  b.addEventListener('click',()=>{row.hidden=!row.hidden;b.setAttribute('aria-expanded',!row.hidden);if(!row.hidden)row.querySelector('input').focus()});
  const ap=row.querySelector('[data-promo-apply]'),inp=row.querySelector('input'),msg=row.querySelector('.promo-msg');
  const check=()=>{const v=inp.value.trim().toUpperCase();inp.value=v;msg.className='promo-msg';
    if(!v){msg.textContent='Enter a code first.';return}
    if(!/^[A-Z0-9]{4,14}$/.test(v)){msg.textContent='Codes use letters and numbers only.';msg.classList.add('bad');return}
    msg.textContent='We couldn’t find “'+v+'”. Check the spelling and the dates it covers.';msg.classList.add('bad')};
  ap.addEventListener('click',check);inp.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();check()}});
});

/* ---------- flights: show star prices when "pay with gold stars" was ticked ---------- */
if(location.pathname==='/book/flights'&&new URLSearchParams(location.search).get('stars')==='1'){
  const intl=()=>{const q=new URLSearchParams(location.search);return q.get('from')==='ACC'||q.get('to')==='ACC'};
  const paint=()=>$$('.fare:not(.soldout)').forEach(b=>{if(b.querySelector('.fare-stars'))return;const pe=b.classList.contains('pe');
    const n=pe?(intl()?null:28000):(intl()?24000:18000);if(!n)return;const s=document.createElement('small');s.className='fare-stars';s.textContent='or '+n.toLocaleString('en-GB')+' stars + taxes';b.appendChild(s)});
  const list=$('#flightList')||$('main');new MutationObserver(paint).observe(list,{childList:true,subtree:true});paint();
  const bar=document.createElement('div');bar.className='callout';bar.style.marginTop='14px';bar.innerHTML='<span>Showing gold-star prices too. You’d choose stars or cash at payment; taxes are always paid in cash.</span>';
  const ins=$('.flow .callout')||$('#flightList');ins&&ins.parentNode.insertBefore(bar,ins);
}

/* ---------- confirmation: add to calendar (.ics) ---------- */
$$('[data-ics]').forEach(b=>b.addEventListener('click',()=>{
  const s=booking()||{};const legs=[];
  const add=(leg,date,from,to)=>{if(!leg||!date)return;const st=new Date(date+'T00:00:00+01:00');const a=new Date(st.getTime()+leg.dep*60000),e=new Date(st.getTime()+leg.arr*60000);legs.push({no:leg.no,a,e,from,to})};
  add(s.out,s.dep,s.from,s.to);add(s.back,s.ret,s.to,s.from);
  if(!legs.length){const d=new Date(Date.now()+7*864e5);d.setUTCHours(6,35,0,0);legs.push({no:'QI 318',a:d,e:new Date(d.getTime()+85*60000),from:'QUO',to:'LOS'})}
  const f=d=>d.toISOString().replace(/[-:]/g,'').replace(/\.\d{3}/,'');
  const ev=legs.map((l,i)=>['BEGIN:VEVENT','UID:ibom-'+Date.now()+'-'+i+'@ibomairredesign.vercel.app','DTSTAMP:'+f(new Date()),'DTSTART:'+f(l.a),'DTEND:'+f(l.e),
    'SUMMARY:Ibom Air '+l.no+': '+(CITY[l.from]||l.from)+' to '+(CITY[l.to]||l.to),'LOCATION:'+(CITY[l.from]||l.from)+' ('+l.from+')',
    'DESCRIPTION:Booking '+(s.ref||'6XK2PQ')+'. Online check-in opens 24 hours before departure.','BEGIN:VALARM','TRIGGER:-PT24H','ACTION:DISPLAY','DESCRIPTION:Check in for '+l.no,'END:VALARM','END:VEVENT'].join('\r\n'));
  const ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Ibom Air redesign//EN','CALSCALE:GREGORIAN',...ev,'END:VCALENDAR'].join('\r\n');
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([ics],{type:'text/calendar'}));a.download='ibom-air-trip.ics';document.body.appendChild(a);a.click();a.remove();
  say('Calendar file downloaded. Open it to add your flights.');
}));

/* ---------- boarding pass: print / save as PDF ---------- */
$$('[data-print]').forEach(b=>b.addEventListener('click',()=>{if(b.hasAttribute('data-pdf'))say('Choose “Save as PDF” as the printer.');setTimeout(()=>window.print(),b.hasAttribute('data-pdf')?600:0)}));

/* ---------- manage trip: change flight & cancel ---------- */
$$('[data-change-flight]').forEach(a=>{const s=booking();if(s&&s.from&&s.to)a.href='/book/flights?'+new URLSearchParams({from:s.from,to:s.to,dep:s.dep||'',ret:s.ret||'',adt:1,chd:0,inf:0,cabin:'Y'})});
$$('[data-cancel]').forEach(b=>b.addEventListener('click',()=>{const s=booking();const ref=(s&&s.ref)||'6XK2PQ';
  modal(`<h2>Cancel booking ${esc(ref)}?</h2>
  <p>Cancellations are handled by our reservations team. Voluntary refunds carry a 25% surcharge, and you need to cancel at least 4 hours before departure to avoid a no-show.</p>
  <ul class="fx-list"><li>Refund goes back to the way you paid</li><li>Unused Ibom Flyer stars are returned</li><li><a href="/travel-information/refund-policy">Read the refund policy</a></li></ul>
  <div class="fx-btns"><button class="btn btn-line" data-fx-close>Keep my booking</button><a class="btn btn-primary" href="mailto:reservations@ibomair.com?subject=${encodeURIComponent('Cancel booking '+ref)}&body=${encodeURIComponent('Hello, please cancel booking '+ref+'.')}">Email reservations</a></div>`)}));

/* ---------- forms that used to only toast ---------- */
$$('form.demo').forEach(f=>{const c=f.cloneNode(true);f.replaceWith(c);c.addEventListener('submit',e=>{e.preventDefault();
  const req=[...c.querySelectorAll('[required]')].find(i=>!i.value.trim());if(req){req.focus();say('Please fill in every required field.');return}
  const em=c.querySelector('input[type=email]');if(em&&em.value.trim()&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em.value.trim())){em.focus();say('Enter a valid email address.');return}
  if(em&&!em.value.trim()&&c.querySelectorAll('input,textarea').length<=2){em.focus();say('Enter your email address.');return}
  const name=(c.querySelector('[name=name],#fbName')||{}).value;
  c.innerHTML=`<div class="fx-done"><span class="fx-tick" aria-hidden="true">✓</span><h3>Thank you${name?', '+esc(name.split(' ')[0]):''}</h3><p>${esc(c.dataset.ok||'We’ve got it. This sample keeps it on your device and doesn’t send it anywhere.')}</p></div>`;c.setAttribute('tabindex','-1');c.focus()})});
$$('form.signup-form,.signup form').forEach(f=>{if(f.classList.contains('demo'))return;f.addEventListener('submit',e=>{e.preventDefault();const em=f.querySelector('input[type=email]');
  if(em&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em.value.trim())){em.focus();say('Enter a valid email address.');return}
  f.innerHTML='<p class="fx-inline">✓ You’re on the list. (Sample: no email is stored or sent.)</p>'})});

/* ---------- member app ---------- */
if(document.body.dataset.flow==='app'){
  const KEY='ibom-profile';let P={};try{P=JSON.parse(localStorage.getItem(KEY))||{}}catch(e){}
  const FIELDS={personal:[['Email','email','text'],['Mobile','mobile','tel'],['Nationality','nat','text']],
    travel:[['Home airport','home',['Uyo (QUO)','Lagos (LOS)','Abuja (ABV)','Port Harcourt (PHC)','Calabar (CBQ)','Enugu (ENU)','Accra (ACC)']],['Seat','seat',['Window, front of cabin','Aisle, front of cabin','Window','Aisle','No preference']],['Meal','meal',['No preference','Vegetarian','No pork','Low sugar']],['Assistance','assist',['None','Wheelchair to the aircraft','Wheelchair to the seat','Travelling with an infant']]]};
  const rowsOf=card=>$$('.pr-row',card);
  const apply=()=>{for(const [k,arr] of Object.entries(FIELDS)){const btn=$(`[data-edit="${k}"]`);if(!btn)continue;const card=btn.closest('.card');
    arr.forEach(([lbl,key])=>{if(P[key]==null)return;const r=rowsOf(card).find(r=>r.querySelector('span').textContent.trim()===lbl||r.querySelector('span').dataset.k===key);if(r)r.querySelector('b').textContent=P[key]})}};
  apply();
  $$('[data-edit]').forEach(btn=>btn.addEventListener('click',()=>{const k=btn.dataset.edit,card=btn.closest('.card');
    const val=lbl=>{const r=rowsOf(card).find(r=>r.querySelector('span').textContent.trim()===t(lbl)||r.querySelector('span').textContent.trim()===lbl);return r?r.querySelector('b').textContent:''};
    modal(`<h2>${k==='personal'?'Edit personal details':'Edit travel preferences'}</h2>
      ${k==='personal'?'<p class="fx-sub">To change the name on your account, contact us with your ID. Names must match your travel documents.</p>':''}
      <form class="fx-form">${FIELDS[k].map(([lbl,key,type])=>Array.isArray(type)
        ?`<label class="fx-fld"><span>${esc(t(lbl))}</span><select name="${key}">${type.map(o=>`<option${o===val(lbl)?' selected':''}>${esc(o)}</option>`).join('')}</select></label>`
        :`<label class="fx-fld"><span>${esc(t(lbl))}</span><input name="${key}" type="${type}" value="${esc(P[key]||val(lbl))}" autocomplete="off"></label>`).join('')}
      <div class="fx-btns"><button type="button" class="btn btn-line" data-fx-close>${t('Cancel')}</button><button class="btn btn-primary">${t('Save')}</button></div></form>`,
    {onOpen:(m,close)=>{$('form',m).addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(e.target);
      if(fd.get('email')!=null&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(String(fd.get('email')).trim())&&!String(fd.get('email')).includes('•')){say('Enter a valid email address.');return}
      for(const [key,v] of fd.entries())P[key]=String(v).trim();try{localStorage.setItem(KEY,JSON.stringify(P))}catch(x){}
      FIELDS[k].forEach(([lbl,key])=>{const r=rowsOf(card).find(r=>{const s=r.querySelector('span').textContent.trim();return s===lbl||s===t(lbl)});if(r&&P[key]!=null)r.querySelector('b').textContent=P[key]});
      close();say('Saved on this device.')})}})}));

  /* claim missing stars */
  $$('[data-claim]').forEach(b=>b.addEventListener('click',()=>modal(`<h2>Claim missing stars</h2><p class="fx-sub">For flights in the last 6 months. Claims open 14 days after you fly.</p>
    <form class="fx-form"><label class="fx-fld"><span>${t('Booking reference')}</span><input name="ref" required maxlength="6" placeholder="e.g. K7QX2M" style="text-transform:uppercase"></label>
    <label class="fx-fld"><span>${t('Flight')}</span><input name="no" required placeholder="e.g. QI 0312"></label>
    <label class="fx-fld"><span>${t('Date')}</span><input name="date" type="date" required></label>
    <div class="fx-btns"><button type="button" class="btn btn-line" data-fx-close>${t('Cancel')}</button><button class="btn btn-primary">${t('Submit')}</button></div></form>`,
    {onOpen:(m,close)=>{const d=$('input[type=date]',m);const now=new Date();d.max=new Date(now-14*864e5).toISOString().slice(0,10);d.min=new Date(now-183*864e5).toISOString().slice(0,10);
      $('form',m).addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(e.target);
        if(!/^[A-Za-z0-9]{6}$/.test(fd.get('ref'))){say('Booking references have 6 letters and numbers.');return}
        $('.fx-box',m).innerHTML=`<div class="fx-done"><span class="fx-tick" aria-hidden="true">✓</span><h3>Claim noted</h3><p>${esc(String(fd.get('ref')).toUpperCase())} on ${esc(fd.get('no'))}. Claims are usually checked within 14 days. (Sample: nothing is sent.)</p><div class="fx-btns"><button class="btn btn-primary" data-fx-close>${t('Done')}</button></div></div>`})}})));

  /* sign out of other devices */
  $$('[data-signout-others]').forEach(b=>{b.addEventListener('click',()=>{
    const r=$$('.pr-row',b.closest('.card')).filter(r=>!/This browser|Bra|Ce navigateur|Wannan|Aṣàwákiri/.test(r.textContent));r.forEach(x=>x.remove());b.disabled=true;say('Signed out everywhere except this browser.')})});

  /* trip sheet: change seat / add a bag */
  const SEATS=['3A','3C','4A','4C','5A','5D','6A','6C','7A','7D','8C','9D'];
  const TS={};try{Object.assign(TS,JSON.parse(localStorage.getItem('ibom-trip-edits'))||{})}catch(e){}
  const saveTS=()=>{try{localStorage.setItem('ibom-trip-edits',JSON.stringify(TS))}catch(e){}};
  const fact=(c,lbl)=>$$('.sh-facts div',c).find(d=>{const s=d.querySelector('dt').textContent.trim();return s===lbl||s===t(lbl)});
  const tripId=c=>{const ref=fact(c,'Booking');return ref?ref.querySelector('dd').textContent.trim()+'|'+(fact(c,'Flight')||{querySelector:()=>({textContent:''})}).querySelector('dd').textContent.trim():''};
  const sheet=$('#sheet');
  if(sheet){
    new MutationObserver(()=>{const c=$('.sheet-c',sheet);const id=tripId(c);if(!id||!TS[id])return;const sf=fact(c,'Seat'),bf=fact(c,'Bags');
      if(TS[id].seat&&sf)sf.querySelector('dd').textContent=TS[id].seat;if(TS[id].bags&&bf)bf.querySelector('dd').textContent=TS[id].bags+' × 20 kg'}).observe($('.sheet-c',sheet),{childList:true});
    sheet.addEventListener('click',e=>{const b=e.target.closest('[data-sh]');if(!b)return;const c=$('.sheet-c',sheet);const id=tripId(c);TS[id]=TS[id]||{};
      const old=$('.sh-edit',c);old&&old.remove();const box=document.createElement('div');box.className='sh-edit';
      if(b.dataset.sh==='seat'){const cur=fact(c,'Seat').querySelector('dd').textContent.trim();
        box.innerHTML=`<p><b>${t('Change seat')}</b> · ${t('Available')}</p><div class="sh-seats">${SEATS.map(s=>`<button class="${s===cur?'on':''}" data-seat="${s}" ${s===cur?'aria-pressed="true"':''}>${s}</button>`).join('')}</div><small>Rows 1 to 3 are Premium Economy. Seats in your fare are free to change.</small>`;
        box.addEventListener('click',ev=>{const s=ev.target.closest('[data-seat]');if(!s)return;TS[id].seat=s.dataset.seat;saveTS();fact(c,'Seat').querySelector('dd').textContent=s.dataset.seat;$$('[data-seat]',box).forEach(x=>{x.classList.toggle('on',x===s);x.setAttribute('aria-pressed',x===s)});say('Seat changed to '+s.dataset.seat+'.')});
      }else{let n=+(fact(c,'Bags').querySelector('dd').textContent.match(/\d+/)||[1])[0];const base=1;
        const draw=()=>{const extra=Math.max(0,n-base);box.innerHTML=`<p><b>${t('Add a bag')}</b></p><div class="sh-bag"><button data-b="-1" aria-label="Remove bag" ${n<=base?'disabled':''}>−</button><output>${n} × 20 kg</output><button data-b="1" aria-label="Add bag" ${n>=4?'disabled':''}>+</button><span>${extra?'+ ₦'+(extra*15000).toLocaleString('en-GB'):'Included'}</span></div><small>Extra bags are ₦15,000 each, paid at check-in in this sample.</small>`};
        draw();box.addEventListener('click',ev=>{const s=ev.target.closest('[data-b]');if(!s)return;n=Math.min(4,Math.max(base,n+ +s.dataset.b));TS[id].bags=n;saveTS();fact(c,'Bags').querySelector('dd').textContent=n+' × 20 kg';draw()});
      }
      $('.sh-acts',c).after(box);box.querySelector('button')&&box.querySelector('button').focus();
    });
  }
}
})();
