/* Ibom Air concept: booking product (sample data only; nothing is sent anywhere) */
(function(){
const $=window.$,$$=window.$$;
const page=document.body.dataset.flow;
const KEY='ibomair-concept-booking';
const load=()=>{try{return JSON.parse(sessionStorage.getItem(KEY))||null}catch(e){return null}};
const save=s=>{try{sessionStorage.setItem(KEY,JSON.stringify(s))}catch(e){}};
const naira=n=>'₦'+Math.round(n).toLocaleString('en-NG');
const COORD={QUO:[7.93,5.03],LOS:[3.32,6.58],ABV:[7.26,9.0],ACC:[-0.17,5.6],CBQ:[8.35,4.98],ENU:[7.56,6.47],PHC:[6.95,5.01]};
const km=(a,b)=>{const [x1,y1]=COORD[a],[x2,y2]=COORD[b];const R=6371,r=Math.PI/180;const d=Math.acos(Math.sin(y1*r)*Math.sin(y2*r)+Math.cos(y1*r)*Math.cos(y2*r)*Math.cos((x2-x1)*r));return R*d};
const fmtDur=m=>`${Math.floor(m/60)}h ${String(m%60).padStart(2,'0')}m`;
const t2s=m=>`${String(Math.floor(m/60)%24).padStart(2,'0')}:${String(m%60).padStart(2,'0')}`;
const dLabel=iso=>new Date(iso+'T12:00:00').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'});
const intl=(a,b)=>a==='ACC'||b==='ACC';
function hash(s){let h=7;for(const c of s)h=(h*31+c.charCodeAt(0))>>>0;return h}
function schedule(from,to,date){
  const d=km(from,to),dur=Math.round((30+d/9.5)/5)*5;
  const base=Math.round((52000+d*95)/500)*500,h=hash(from+to+date);
  const slots=[6*60+50,9*60+35,12*60+20,15*60+5,17*60+45].filter((_,i)=>((h>>i)&3)!==0||i===0).slice(0,4);
  return slots.map((dep,i)=>{const k=(h>>(i*3))%7;const no='QI '+(300+((hash(from+to)%60)*2)+i*2);
    const ac=(i+h)%2?'Airbus A220-300':'Bombardier CRJ900';
    const demand=1+((k%4)*.08)+(dep>15*60?.06:0);
    return {no,dep,arr:dep+dur,dur,ac,fares:{
      D:{name:'Economy Discount',price:Math.round(base*demand/100)*100,sold:k===5},
      F:{name:'Economy Flex',price:Math.round(base*1.28*demand/100)*100,sold:false},
      W:{name:'Premium Economy',price:Math.round(base*1.85*demand/100)*100,sold:k===2}}}});
}
const FARE_INFO={
  D:{bag:'20 kg checked bag',cabin:'1 cabin bag + 1 personal item',chg:'Changes: fee + fare difference',ref:'Refund: 25% surcharge',stars:'Earn gold stars'},
  F:{bag:'20 kg checked bag',cabin:'1 cabin bag + 1 personal item',chg:'Changes: lower fee + fare difference',ref:'Refund: 25% surcharge',stars:'Earn more gold stars'},
  W:{bag:'30 kg checked bag',cabin:'Handbag + small trolley',chg:'Changes: fee + fare difference',ref:'Refund: 25% surcharge',stars:'Priority boarding · enhanced service'}
};
const STEPS=['Flights','Passengers','Seats','Extras','Review & pay'];
function steps(i){const el=$('#steps');if(!el)return;el.innerHTML=STEPS.map((s,k)=>`<li class="${k<i?'done':k===i?'on':''}">${s}</li>`).join('')}
const PLANE='<svg viewBox="0 0 24 24"><g transform="translate(24 0) scale(-1 1)"><path d="M2 14l8-2 6-8h3l-3 8 5-1 2-3h1l-1 5 1 5h-1l-2-3-5-1 3 8h-3l-6-8-8-2z"/></g></svg>';
function paxMix(s){const a=+s.adt||+s.pax||1,c=+s.chd||0,i=+s.inf||0;return {a,c,i}}
function paxCount(s){const {a,c}=paxMix(s);return a+c}
function paxLabel(s){const {a,c,i}=paxMix(s);const p=[`${a} adult${a>1?'s':''}`];if(c)p.push(`${c} child${c>1?'ren':''}`);if(i)p.push(`${i} infant${i>1?'s':''}`);return p.join(', ')}
const fareUnits=s=>{const {a,c,i}=paxMix(s);return a+c*.75+i*.1};
function totals(s){
  const u=fareUnits(s);let fare=0;['out','back'].forEach(k=>{if(s[k])fare+=Math.round(s[k].price*u/100)*100});
  const taxes=Math.round(fare*.12/100)*100;
  const bags=(s.extras&&s.extras.bags||0)*(intl(s.from,s.to)?28000:15000);
  const prio=(s.extras&&s.extras.prio||0)*5000*paxCount(s);
  return {fare,taxes,bags,prio,total:fare+taxes+bags+prio};
}
function summary(s){
  const el=$('#summary');if(!el||!s)return;const t=totals(s),n=paxCount(s);
  const leg=(k,l)=>s[k]?`<div class="line"><span>${l} · ${s[k].no}<br><small>${dLabel(k==='out'?s.dep:s.ret)} · ${t2s(s[k].dep)} to ${t2s(s[k].arr)}</small></span><b>${naira(Math.round(s[k].price*fareUnits(s)/100)*100)}</b></div>`:'';
  el.innerHTML=`<div class="s-head"><small>Your trip · ${paxLabel(s)} · ${s.cabin==='W'?'Premium':'Economy'}</small><div class="s-route"><b>${s.from}</b>${PLANE}<b>${s.to}</b></div><small style="text-transform:none;letter-spacing:0">${cityName(s.from)} to ${cityName(s.to)}${s.ret?' · Return':' · One way'}</small></div>
  <div class="s-body">${leg('out','Depart')}${leg('back','Return')}
  ${!s.out?'<p class="note" style="margin:0">Choose a flight to see your fare.</p>':''}
  ${t.taxes?`<div class="line"><span>Taxes & charges</span><b>${naira(t.taxes)}</b></div>`:''}
  ${t.bags?`<div class="line"><span>Extra bags</span><b>${naira(t.bags)}</b></div>`:''}
  ${t.prio?`<div class="line"><span>Priority boarding</span><b>${naira(t.prio)}</b></div>`:''}
  <div class="total"><span>Total</span><b>${naira(t.total)}</b></div>
  <p class="note">Sample fares for this concept, not real prices.</p></div>`;
}
const defaults=()=>({from:'QUO',to:'LOS',dep:isoIn(7),ret:isoIn(14),adt:1,chd:0,inf:0,cabin:'Y'});

/* ---------- flights ---------- */
if(page==='flights'){
  const p=new URLSearchParams(location.search);const prev=load()||{};
  let s=Object.assign(defaults(),{from:p.get('from')||prev.from||'QUO',to:p.get('to')||prev.to||'LOS',dep:p.get('dep')||prev.dep||isoIn(7),ret:p.has('ret')?p.get('ret'):(prev.ret??isoIn(14)),adt:+(p.get('adt')||p.get('pax')||prev.adt||prev.pax||1),chd:+(p.has('adt')?p.get('chd')||0:prev.chd||0),inf:+(p.has('adt')?p.get('inf')||0:prev.inf||0),cabin:p.get('cabin')||prev.cabin||'Y'});
  if(s.from===s.to)s.to=s.from==='QUO'?'LOS':'QUO';
  s.out=null;s.back=null;let phase='out';
  steps(0);
  function render(){
    const from=phase==='out'?s.from:s.to,to=phase==='out'?s.to:s.from,date=phase==='out'?s.dep:s.ret;
    $('#legTitle').innerHTML=`${phase==='out'?'Choose your departing flight':'Choose your return flight'}`;
    $('#legSub').textContent=`${cityName(from)} (${from}) to ${cityName(to)} (${to}) · ${dLabel(date)}`;
    const days=[-3,-2,-1,0,1,2,3].map(k=>{const d=new Date(date+'T12:00:00');d.setDate(d.getDate()+k);return d.toISOString().slice(0,10)});
    $('#datebar').innerHTML=days.map(d=>{const min=Math.min(...schedule(from,to,d).map(f=>f.fares.D.sold?f.fares.F.price:f.fares.D.price));const past=d<isoIn(0);return `<button data-d="${d}" class="${d===date?'on':''}" ${past?'disabled style="opacity:.35"':''}>${new Date(d+'T12:00:00').toLocaleDateString('en-GB',{weekday:'short'})}<b>${new Date(d+'T12:00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short'})}</b><span>${naira(min)}</span></button>`}).join('');
    $$('#datebar button').forEach(b=>b.onclick=()=>{if(phase==='out')s.dep=b.dataset.d;else s.ret=b.dataset.d;render()});
    const list=schedule(from,to,date);
    $('#flights').innerHTML=list.map((f,i)=>`<article class="flight" data-i="${i}">
      <div class="f-row"><div class="f-info">
        <div class="f-time"><b class="tnum">${t2s(f.dep)}</b><span>${from}</span></div>
        <div class="f-mid">${fmtDur(f.dur)}<div class="bar"></div>Direct</div>
        <div class="f-time" style="text-align:right"><b class="tnum">${t2s(f.arr)}</b><span>${to}</span></div>
        <div class="f-meta"><span>${f.no}</span><span>·</span><span>${f.ac}</span>${i===0?'<span class="tag o">Earliest</span>':''}</div>
      </div>
      ${['D','W'].map(c=>{const fa=c==='D'?(f.fares.D.sold?f.fares.F:f.fares.D):f.fares.W;const sold=c==='W'&&f.fares.W.sold;return `<button class="fare ${c==='W'?'pe':''} ${sold?'soldout':''}" data-c="${c==='D'?(f.fares.D.sold?'F':'D'):'W'}" ${sold?'disabled':''}><small>${c==='W'?'Premium Economy':'Economy'}</small><b class="tnum">${sold?'Sold out':naira(fa.price)}</b><span>${sold?'Try another flight':(c==='D'&&!f.fares.D.sold?'Lowest fare':fa.name)}</span></button>`}).join('')}
      </div><div class="fare-detail"></div></article>`).join('');
    $$('.fare:not([disabled])').forEach(b=>b.onclick=()=>{
      const card=b.closest('.flight'),f=list[+card.dataset.i],c=b.dataset.c;
      $$('.flight').forEach(x=>{x.classList.remove('sel');$$('.fare',x).forEach(y=>y.classList.remove('on'))});
      card.classList.add('sel');b.classList.add('on');
      const opts=c==='W'?['W']:['D','F'].filter(k=>!f.fares[k].sold);
      card.querySelector('.fare-detail').innerHTML=opts.map(k=>`<div><label class="chk" style="margin-bottom:8px"><input type="radio" name="fam" value="${k}" ${k===c?'checked':''}><b style="margin:0">${f.fares[k].name} · ${naira(f.fares[k].price)}</b></label><ul>${Object.values(FARE_INFO[k]).map(v=>`<li>${v}</li>`).join('')}</ul></div>`).join('')+`<div style="display:flex;align-items:flex-end;justify-content:flex-end"><button class="btn btn-primary" id="pick">Select this flight <span class="arr">→</span></button></div>`;
      $('#pick').onclick=()=>{const k=(card.querySelector('input[name=fam]:checked')||{}).value||c;
        s[phase]={no:f.no,dep:f.dep,arr:f.arr,dur:f.dur,ac:f.ac,fare:k,fareName:f.fares[k].name,price:f.fares[k].price};save(s);summary(s);
        if(phase==='out'&&s.ret){phase='back';render();scrollTo({top:$('#legTitle').offsetTop-120,behavior:'smooth'})}else{location.href='/book/passengers'}};
    });
    summary(s);
  }
  $('#editSearch').onclick=()=>{$('#editPanel').hidden=!$('#editPanel').hidden};
  render();
}

/* ---------- passengers ---------- */
if(page==='passengers'){
  const s=load()||Object.assign(defaults(),{out:schedule('QUO','LOS',isoIn(7)).map(f=>({no:f.no,dep:f.dep,arr:f.arr,dur:f.dur,ac:f.ac,fare:'D',fareName:'Economy Discount',price:f.fares.D.price}))[0]});
  steps(1);summary(s);const n=paxCount(s);s.passengers=s.passengers||[];
  const {a:na,c:nc,i:ni}=paxMix(s);const types=[...Array(na).fill('Adult'),...Array(nc).fill('Child'),...Array(ni).fill('Infant')];
  $('#paxForms').innerHTML=types.map((ty,i)=>{const p=s.passengers[i]||{};const minor=ty!=='Adult';return `<div class="pax-card" data-p data-type="${ty}"><h3><span class="tag ${ty==='Infant'?'o':''}">${i+1}</span> ${ty}${ty==='Child'?' · 2 to 11 years':ty==='Infant'?' · under 2, on Adult 1’s lap':''}</h3>
    <div class="form-grid">
      <div class="fld box"><label>Title</label><select name="title">${minor?'<option>Master</option><option>Miss</option>':'<option>Mr</option><option>Mrs</option><option>Ms</option><option>Dr</option>'}</select></div>
      ${minor?`<div class="fld box"><label>Date of birth</label><input name="dob" type="date" required value="${p.dob||''}"></div>`:`<div class="fld box"><label>Ibom Flyer number (optional)</label><input name="flyer" placeholder="Earn gold stars" value="${p.flyer||''}"></div>`}
      <div class="fld box"><label>First name</label><input name="first" required value="${p.first||''}" placeholder="As on ID${ty==='Infant'?' or birth certificate':''}"></div>
      <div class="fld box"><label>Last name</label><input name="last" required value="${p.last||''}" placeholder="As on ID"></div>
    </div>${minor?`<p class="note">${ty==='Infant'?'A birth certificate can be used as ID for infants.':'Children need a photo ID to board.'}</p>`:''}</div>`}).join('');
  $('#paxForm').addEventListener('submit',e=>{e.preventDefault();
    s.passengers=$$('.pax-card[data-p]').map(c=>Object.fromEntries($$('input,select',c).map(i=>[i.name,i.value.trim()])));
    s.contact={email:$('#email').value,phone:$('#phone').value,wa:$('#optWa').checked,sms:$('#optSms').checked};save(s);location.href='/book/seats'});
}

/* ---------- seats ---------- */
if(page==='seats'){
  const s=load()||defaults();steps(2);summary(s);const n=paxCount(s);
  const legs=['out','back'].filter(k=>s[k]);if(!legs.length)legs.push('out');
  s.seats=s.seats||{};let leg=legs[0],who=0;
  const names=i=>(s.passengers&&s.passengers[i]&&s.passengers[i].first)||`Passenger ${i+1}`;
  function render(){
    $('#legTabs').innerHTML=legs.map(k=>`<button class="${k===leg?'on':''}" data-k="${k}">${k==='out'?s.from+' → '+s.to:s.to+' → '+s.from}</button>`).join('');
    $$('#legTabs button').forEach(b=>b.onclick=()=>{leg=b.dataset.k;who=0;render()});
    const mine=s.seats[leg]||[];
    $('#paxTabs').innerHTML=Array.from({length:n},(_,i)=>`<button class="${i===who?'on':''}" data-i="${i}">${names(i)} · ${mine[i]||'No seat'}</button>`).join('');
    $$('#paxTabs button').forEach(b=>b.onclick=()=>{who=+b.dataset.i;render()});
    const h=hash((s[leg]||{no:'x'}).no+leg);let html='<div class="cabin-label">Premium Economy</div>';
    for(let r=1;r<=20;r++){if(r===4)html+='<div class="cabin-label">Economy</div>';
      const L=['A','B','','C','D'];html+=`<div class="seat-row">`+L.map(c=>{if(!c)return `<span class="rn">${r}</span>`;const id=r+c;const taken=((h>>((r*4+c.charCodeAt(0))%27))&3)===0;const m=mine.indexOf(id);
        return `<button class="seat ${r<=3?'pe':''} ${taken?'taken':''} ${m>-1?'mine':''}" data-s="${id}" ${taken?'disabled':''} aria-label="Seat ${id}, ${r<=3?'Premium Economy':'Economy'}, ${taken?'taken':m>-1?'selected for '+names(m):'available'}" aria-pressed="${m>-1}">${m>-1?(m+1):c}</button>`}).join('')+`</div>`}
    $('#seatmap').innerHTML=html;
    $$('.seat:not([disabled])').forEach(b=>b.onclick=()=>{const id=b.dataset.s;const pe=+id.match(/\d+/)[0]<=3;
      if(pe&&s.cabin!=='W'&&(s[leg]||{}).fare!=='W'){toast('Rows 1 to 3 are Premium Economy. Choose a Premium fare to sit here.');return}
      const arr=s.seats[leg]=(s.seats[leg]||[]);const j=arr.indexOf(id);if(j>-1&&j!==who){toast('That seat is already chosen for another passenger.');return}
      arr[who]=id;if(who<n-1)who++;save(s);render()});
  }
  render();
  $('#seatNext').onclick=()=>{save(s);location.href='/book/extras'};
}

/* ---------- extras ---------- */
if(page==='extras'){
  const s=load()||defaults();steps(3);s.extras=s.extras||{bags:0,prio:0,assist:false};
  const bagP=intl(s.from,s.to)?28000:15000;$('#bagPrice').textContent=naira(bagP)+' each';
  function sync(){$('#bagQty').value=s.extras.bags;$('#prioQty').value=s.extras.prio?'Yes':'No';const pt=$('#prioToggle');pt.textContent=s.extras.prio?'Remove':'Add';pt.setAttribute('aria-pressed',!!s.extras.prio);$('#bagTotal').textContent=s.extras.bags?naira(s.extras.bags*bagP):'None';$('#prioTotal').textContent=s.extras.prio?naira(5000*paxCount(s)):'None';save(s);summary(s)}
  $('#bagMinus').onclick=()=>{s.extras.bags=Math.max(0,s.extras.bags-1);sync()};
  $('#bagPlus').onclick=()=>{s.extras.bags=Math.min(4*paxCount(s),s.extras.bags+1);sync()};
  $('#prioToggle').onclick=()=>{s.extras.prio=s.extras.prio?0:1;sync()};
  $('#assist').checked=!!s.extras.assist;$('#assist').onchange=e=>{s.extras.assist=e.target.checked;save(s)};
  sync();$('#extrasNext').onclick=()=>location.href='/book/review';
}

/* ---------- review ---------- */
if(page==='review'){
  const s=load()||defaults();steps(4);summary(s);const t=totals(s);
  const leg=k=>s[k]?`<div class="card" style="margin-bottom:14px"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><div><span class="tag">${k==='out'?'Depart':'Return'}</span><h3 class="h3" style="margin-top:10px">${k==='out'?cityName(s.from)+' to '+cityName(s.to):cityName(s.to)+' to '+cityName(s.from)}</h3><p class="note" style="margin-top:4px">${dLabel(k==='out'?s.dep:s.ret)} · ${t2s(s[k].dep)} to ${t2s(s[k].arr)} · ${s[k].no} · ${s[k].ac}</p></div><div style="text-align:right"><b>${s[k].fareName}</b><p class="note" style="margin-top:4px">Seats: ${((s.seats||{})[k]||[]).filter(Boolean).join(', ')||'Assigned at check-in'}</p></div></div></div>`:'';
  $('#reviewLegs').innerHTML=leg('out')+leg('back');
  $('#reviewPax').innerHTML=(s.passengers&&s.passengers.length?s.passengers:[{first:'Passenger',last:'1',title:''}]).map(p=>`<li>${p.title||''} ${p.first} ${p.last}${p.flyer?` · Ibom Flyer ${p.flyer}`:''}</li>`).join('');
  $('#payBtn').innerHTML=`Pay ${naira(t.total)} <span class="arr">→</span>`;
  const fail=$('#payFail');$('#previewFail').onclick=()=>{fail.hidden=false;fail.scrollIntoView({behavior:'smooth',block:'center'});fail.focus()};
  $('#retryPay').onclick=()=>{fail.hidden=true;$('#payBtn').focus()};
  $('#payForm').addEventListener('submit',e=>{e.preventDefault();if(!$('#terms').checked){toast('Please accept the conditions of carriage to continue.');$('#terms').focus();return}
    const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';s.ref=Array.from({length:6},()=>A[Math.floor(Math.random()*A.length)]).join('');save(s);location.href='/book/confirmation'});
}

/* ---------- confirmation / trip ---------- */
if(page==='confirmation'||page==='trip'){
  let s=load();
  if(!s||!s.out){s=Object.assign(defaults(),{ref:'6XK2PQ',passengers:[{title:'Ms',first:'Ada',last:'Okon'}],seats:{out:['7A'],back:['9C']}});
    const o=schedule(s.from,s.to,s.dep)[1],b=schedule(s.to,s.from,s.ret)[2];
    s.out={no:o.no,dep:o.dep,arr:o.arr,dur:o.dur,ac:o.ac,fare:'F',fareName:'Economy Flex',price:o.fares.F.price};
    s.back={no:b.no,dep:b.dep,arr:b.arr,dur:b.dur,ac:b.ac,fare:'F',fareName:'Economy Flex',price:b.fares.F.price};}
  $$('[data-ref]').forEach(e=>e.textContent=s.ref||'6XK2PQ');
  const t=totals(s);$$('[data-total]').forEach(e=>e.textContent=naira(t.total));
  const leg=k=>s[k]?`<div class="pass" style="--notch:var(--paper);margin-bottom:18px;box-shadow:var(--shadow-sm)"><div class="pass-main"><div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap"><span class="tag">${k==='out'?'Depart':'Return'} · ${dLabel(k==='out'?s.dep:s.ret)}</span><span class="note" style="margin:0">${s[k].no} · ${s[k].ac}</span></div>
    <div style="display:flex;align-items:center;gap:22px;margin-top:16px"><div class="f-time"><b class="tnum">${t2s(s[k].dep)}</b><span>${k==='out'?s.from:s.to}</span></div><div class="f-mid" style="flex:1">${fmtDur(s[k].dur)}<div class="bar"></div>Direct</div><div class="f-time" style="text-align:right"><b class="tnum">${t2s(s[k].arr)}</b><span>${k==='out'?s.to:s.from}</span></div></div></div>
    <div class="pass-stub"><div class="code"><div><small>Fare</small><b style="font-size:16px;font-weight:600">${s[k].fareName}</b></div></div><div class="code"><div><small>Seat${((s.seats||{})[k]||[]).length>1?'s':''}</small><b>${((s.seats||{})[k]||[]).filter(Boolean).join(' ')||'None'}</b></div></div></div></div>`:'';
  $('#tripLegs').innerHTML=leg('out')+leg('back');
  $$('[data-pax]').forEach(e=>e.innerHTML=(s.passengers||[]).map(p=>`<li><b>${p.title||''} ${p.first} ${p.last}</b>${p.flyer?` · Ibom Flyer ${p.flyer}`:''}</li>`).join('')||'<li>Passenger details on file</li>');
  $$('[data-route]').forEach(e=>e.textContent=cityName(s.to));
}

/* ---------- boarding pass ---------- */
if(page==='bp'){
  const s=load();const p=(s&&s.passengers&&s.passengers[0])||{title:'Ms',first:'Ada',last:'Okon'};
  const leg=(s&&s.out)||{no:'QI 0312',dep:9*60+35,arr:10*60+45};
  $('#bpName').textContent=`${p.last.toUpperCase()}/${p.first.toUpperCase()} ${(p.title||'').toUpperCase()}`;
  $('#bpFrom').textContent=(s&&s.from)||'QUO';$('#bpTo').textContent=(s&&s.to)||'LOS';
  $('#bpFromC').textContent=cityName((s&&s.from)||'QUO');$('#bpToC').textContent=cityName((s&&s.to)||'LOS');
  $('#bpFlight').textContent=leg.no;$('#bpDep').textContent=t2s(leg.dep);$('#bpBoard').textContent=t2s(leg.dep-30);
  $('#bpSeat').textContent=((s&&s.seats&&s.seats.out)||['7A'])[0]||'7A';$('#bpDate').textContent=dLabel((s&&s.dep)||isoIn(1));
  $('#bpRef').textContent=(s&&s.ref)||'6XK2PQ';
}

/* ---------- flight status ---------- */
if(page==='status'){
  const p=new URLSearchParams(location.search);const from=p.get('from')||'QUO',to=p.get('to')||'';
  const routes=to?[[from,to]]:CITIES.map(c=>c[0]).filter(c=>c!==from).map(c=>[from,c]);
  const now=new Date(),mins=now.getHours()*60+now.getMinutes();
  const rows=[];routes.forEach(([a,b])=>schedule(a,b,isoIn(0)).forEach(f=>rows.push({a,b,f})));
  rows.sort((x,y)=>x.f.dep-y.f.dep);
  $('#statusTitle').textContent=to?`${cityName(from)} to ${cityName(to)} · today`:`Departures from ${cityName(from)} · today`;
  $('#statusList').innerHTML=rows.map(({a,b,f})=>{const late=(hash(f.no+a+b)%6)===0?15+(hash(f.no)%3)*10:0;const d=f.dep+late,ar=f.arr+late;
    let st,cls,prog=0;if(mins<d-40){st=late?`Delayed ${late} min`:'On time';cls=late?'late':'ok'}else if(mins<d){st='Boarding';cls='ok'}else if(mins<ar){st='In the air';cls='air';prog=(mins-d)/(ar-d)}else{st='Landed';cls='ok';prog=1}
    return `<div class="status-card"><div><div class="route"><b>${a}</b><span class="f-mid" style="min-width:90px">${fmtDur(f.dur)}<div class="bar"></div></span><b>${b}</b></div><p class="note" style="margin-top:6px">${f.no} · Scheduled ${t2s(f.dep)} → ${t2s(f.arr)}${late?` · Expected ${t2s(d)}`:''} · ${f.ac}</p>${prog?`<div class="progress" style="margin-top:12px;max-width:360px"><i style="width:${Math.round(prog*100)}%"></i></div>`:''}</div><span class="st ${cls}">${st}</span></div>`}).join('');
}

/* ---------- flyer account (portal) ---------- */
if(page==='account'){
  const secs=$$('.pm-sec'),links=$$('.pn-nav .pn-link');
  const h=new Date().getHours(),g=$('#ptGreet');
  const dp=$('#ptDeparts');if(dp){const d=Math.ceil((new Date('2026-12-19T07:15:00+01:00')-Date.now())/864e5);dp.textContent=d>1?'Departs in '+d+' days':d===1?'Departs tomorrow':d===0?'Departs today':'Sample trip'}if(g)g.textContent=h<12?'Good morning':h<17?'Good afternoon':'Good evening';
  function grow(root){$$('[data-w]',root).forEach(i=>{if(i.tagName==='I'){i.style.width='0';setTimeout(()=>i.style.width=i.dataset.w+'%',120)}})}
  function show(k,focus){
    if(!secs.some(s=>s.dataset.sec===k))k='overview';
    secs.forEach(s=>s.hidden=s.dataset.sec!==k);
    links.forEach(l=>{const on=l.dataset.sec===k;l.classList.toggle('on',on);on?l.setAttribute('aria-current','page'):l.removeAttribute('aria-current')});
    const sec=$('#sec-'+k);window.paint&&window.paint(sec);grow(sec);
    const on=links.find(l=>l.dataset.sec===k);on&&on.scrollIntoView&&matchMedia('(max-width:900px)').matches&&on.scrollIntoView({inline:'center',block:'nearest'});
    if(focus){const h1=sec.querySelector('h1');if(h1){h1.tabIndex=-1;h1.focus({preventScroll:true})}window.scrollTo({top:0,behavior:window.REDUCE?'auto':'smooth'})}
  }
  addEventListener('hashchange',()=>show(location.hash.slice(1),true));
  show(location.hash.slice(1),false);
  const f=$('#ptFilter');f&&f.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    $$('button',f).forEach(x=>x.classList.toggle('on',x===b));
    $$('#ptStatement tr').forEach(r=>r.hidden=b.dataset.f!=='all'&&r.dataset.k!==b.dataset.f)});
  const lite=$('#pLite');if(lite){lite.checked=!!window.LITE;lite.addEventListener('change',()=>{const t=document.querySelector('[data-lite]');t?t.click():toast('Data saver lives in the footer.')})}
}
})();
