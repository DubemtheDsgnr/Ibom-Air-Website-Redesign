/* Ibom Flyer app: log in, create account, member app. Sample data only; nothing is sent or stored. */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const flow=document.body.dataset.flow;
const say=m=>window.toast&&window.toast(m);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const signIn=()=>{try{sessionStorage.setItem('ibom-in','1')}catch(e){}};

/* password eye (both auth pages) */
document.addEventListener('click',e=>{const b=e.target.closest('.au-eye');if(!b)return;const i=document.getElementById(b.dataset.eye);if(!i)return;
  const show=i.type==='password';i.type=show?'text':'password';b.classList.toggle('on',show);b.setAttribute('aria-pressed',show);b.setAttribute('aria-label',show?'Hide password':'Show password')});

function busy(btn,ms,then){btn.classList.add('busy');btn.disabled=true;setTimeout(then,reduce?0:ms)}

/* ---------------- log in ---------------- */
if(flow==='login'){
  const f=$('#auLogin'),btn=$('.au-btn',f),t=$('.t',btn);let mode='pw',sent=false,timer;
  $$('.au-method button').forEach(b=>b.addEventListener('click',()=>{
    mode=b.dataset.m;$$('.au-method button').forEach(x=>x.setAttribute('aria-selected',x===b));
    $('.m-pw',f).hidden=mode!=='pw';$('.m-otp',f).hidden=mode!=='otp';
    t.textContent=mode==='pw'?'Log in':(sent?'Verify and log in':'Send code');
  }));
  $('[data-forgot]').addEventListener('click',()=>{const p=$('.au-forgot');p.hidden=!p.hidden});
  function countdown(){let s=30;const c=$('[data-count]');clearInterval(timer);timer=setInterval(()=>{s--;c.textContent='0:'+String(Math.max(s,0)).padStart(2,'0');if(s<=0){clearInterval(timer);$('[data-resend]').innerHTML='Resend code'}},1000)}
  $('[data-resend]').addEventListener('click',()=>{say('A new code would be sent by SMS. This sample sends nothing.');countdown()});
  f.addEventListener('submit',e=>{e.preventDefault();
    if(mode==='otp'&&!sent){busy(btn,700,()=>{btn.classList.remove('busy');btn.disabled=false;sent=true;$('.otp-sent').hidden=false;t.textContent='Verify and log in';countdown()});return}
    busy(btn,900,()=>{signIn();location.href='/ibom-flyer/account'});
  });
}

/* ---------------- create account ---------------- */
if(flow==='create'){
  const f=$('#auCreate'),btn=$('.au-btn',f);
  f.addEventListener('submit',e=>{e.preventDefault();busy(btn,1000,()=>{signIn();$('.au-make').hidden=true;const d=$('.au-done');d.hidden=false;
    const sw=$('.au-switch');sw&&(sw.hidden=true);$('.au-card').scrollIntoView({block:'start',behavior:reduce?'auto':'smooth'});})});
}

/* ---------------- member app ---------------- */
if(flow==='app'){
  signIn();
  const secs=$$('.sec'),links=$$('[data-sec]').filter(a=>a.tagName==='A');
  const greet=$('#pfGreet');if(greet){const h=new Date().getHours();greet.textContent=h<12?'Good morning':h<17?'Good afternoon':'Good evening'}
  const dp=$('#pfDeparts');if(dp){const d=Math.ceil((new Date('2026-12-19T07:15:00+01:00')-Date.now())/864e5);dp.textContent=d>1?'Departs in '+d+' days':d===1?'Departs tomorrow':d===0?'Departs today':'Recent trip'}

  function animate(sec){
    if(sec.id==='sec-home'){const p=$('.hc-prog',sec);p&&requestAnimationFrame(()=>p.classList.add('go'))}
    if(sec.id==='sec-stars'){const b=$('.bars',sec);if(b){b.classList.remove('go');requestAnimationFrame(()=>requestAnimationFrame(()=>b.classList.add('go')))}}
    window.paint&&window.paint(sec);
  }
  function show(k,focus){
    if(!secs.some(s=>s.dataset.sec===k))k='home';
    secs.forEach(s=>s.hidden=s.dataset.sec!==k);
    links.forEach(a=>{const on=a.dataset.sec===k;a.classList.toggle('on',on);on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});
    const sec=$('#sec-'+k);animate(sec);closePops();
    if(focus){window.scrollTo({top:0,behavior:reduce?'auto':'smooth'});const h=sec.querySelector('h1');if(h){h.tabIndex=-1;h.focus({preventScroll:true});h.style.outline='none'}}
  }
  addEventListener('hashchange',()=>show(location.hash.slice(1),true));
  show(location.hash.slice(1),false);

  /* count up */
  $$('[data-count]').forEach(el=>{const n=+el.dataset.count;if(reduce||window.LITE)return;const t0=performance.now();const fmt=v=>Math.round(v).toLocaleString('en-GB');
    const step=t=>{const p=Math.min((t-t0)/1200,1);el.textContent=fmt(n*(1-Math.pow(1-p,3)));p<1&&requestAnimationFrame(step)};requestAnimationFrame(step)});

  /* pop-overs */
  function closePops(except){$$('.pop').forEach(p=>{if(p!==except){p.hidden=true;const b=$(`[data-pop="${p.id.replace('pop-','')}"]`);b&&b.setAttribute('aria-expanded','false')}})}
  $$('[data-pop]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const p=$('#pop-'+b.dataset.pop);const open=p.hidden;closePops(p);p.hidden=!open;b.setAttribute('aria-expanded',open)}));
  document.addEventListener('click',e=>{if(!e.target.closest('.pop'))closePops()});
  $('[data-readall]')&&$('[data-readall]').addEventListener('click',()=>{$$('.nt.new').forEach(n=>n.classList.remove('new'));$('.pf-icon .dot').classList.add('off');$('[data-pop="notif"]').setAttribute('aria-label','Notifications')});
  $$('[data-ptab]').forEach(a=>a.addEventListener('click',()=>setTimeout(()=>ptab(a.dataset.ptab),0)));

  /* card flip */
  const fl=$('.flip');fl&&fl.addEventListener('click',()=>fl.setAttribute('aria-pressed',fl.getAttribute('aria-pressed')!=='true'));

  /* segmented controls */
  function seg(attr,panelAttr){$$(`[${attr}]`).forEach(b=>b.addEventListener('click',()=>{const v=b.getAttribute(attr);
    $$(`[${attr}]`).forEach(x=>x.setAttribute('aria-selected',x===b));$$(`[${panelAttr}]`).forEach(p=>p.hidden=p.getAttribute(panelAttr)!==v);window.paint&&window.paint(document)}))}
  seg('data-tf','data-tl');seg('data-pt','data-pp');
  function ptab(v){const b=$(`[data-pt="${v}"]`);b&&b.click()}

  /* trip sheet */
  const sheet=$('#sheet'),sc=$('.sheet-c',sheet);let last;
  function openTrip(id,from){const tp=$('#sheet-'+id);if(!tp)return;last=from;sc.innerHTML='';sc.appendChild(tp.content.cloneNode(true));sheet.hidden=false;document.body.style.overflow='hidden';
    window.paint&&window.paint(sc);$('.sheet-x',sheet).focus()}
  function closeTrip(){sheet.hidden=true;document.body.style.overflow='';last&&last.focus()}
  $$('[data-trip]').forEach(b=>b.addEventListener('click',()=>openTrip(b.dataset.trip,b)));
  $$('[data-close]',sheet).forEach(b=>b.addEventListener('click',closeTrip));

  /* statement filter + search */
  const list=$('#stList'),q=$('#stQ');let sf='all';
  function filt(){const s=(q.value||'').trim().toLowerCase();let n=0;$$('.ac-row',list).forEach(r=>{const ok=(sf==='all'||r.dataset.k===sf)&&(!s||r.dataset.q.includes(s));r.hidden=!ok;ok&&n++});$('.ac-empty').hidden=n>0}
  $$('[data-sf]').forEach(b=>b.addEventListener('click',()=>{sf=b.dataset.sf;$$('[data-sf]').forEach(x=>x.classList.toggle('on',x===b));filt()}));
  q&&q.addEventListener('input',filt);

  /* rewards */
  $$('[data-rf]').forEach(b=>b.addEventListener('click',()=>{const v=b.dataset.rf;$$('[data-rf]').forEach(x=>x.classList.toggle('on',x===b));$$('.rw').forEach(r=>r.hidden=v!=='all'&&r.dataset.cat!==v)}));
  const md=$('#redeem');let lastR;
  $$('[data-redeem]').forEach(b=>b.addEventListener('click',()=>{lastR=b;$('[data-rt]',md).textContent=b.dataset.redeem.toLowerCase();$('[data-rc]',md).textContent=(+b.dataset.cost).toLocaleString('en-GB')+' stars';
    $('.rd-ask',md).hidden=false;$('.rd-ok',md).hidden=true;md.hidden=false;$('[data-confirm]',md).focus()}));
  $('[data-confirm]',md).addEventListener('click',()=>{$('.rd-ask',md).hidden=true;$('.rd-ok',md).hidden=false;$('.rd-ok [data-mclose]',md).focus()});
  $$('[data-mclose]',md).forEach(b=>b.addEventListener('click',()=>{md.hidden=true;lastR&&lastR.focus()}));

  /* data saver toggle shares the site setting */
  const lite=$('#pLite');if(lite){lite.checked=!!window.LITE;lite.addEventListener('change',()=>{try{localStorage.setItem('ibom-lite',lite.checked?'1':'0')}catch(e){}location.reload()})}
  $$('.tg input').forEach(i=>i.id!=='pLite'&&i.addEventListener('change',()=>say(i.closest('.tg').querySelector('b').textContent+(i.checked?' on':' off')+'. Sample only, not saved.')));

  /* escape closes things */
  document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(!sheet.hidden)closeTrip();else if(!md.hidden){md.hidden=true;lastR&&lastR.focus()}else closePops()});
}
})();
