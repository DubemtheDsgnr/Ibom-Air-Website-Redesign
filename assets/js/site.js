/* Ibom Air concept: shared behaviour */
(function(){
const IMG_BASE='https://www.ibomair.com/wp-content/uploads/';
const IMG={
  fleet:'2020/07/Ibom-Air-Fleet.jpg', jet:'revslider/homesliderv3/A220-300-takeoff.png', crj:'2024/04/CRJ-900-takeoofpng.png',
  clouds:'2023/06/blue-sky-white-clouds-view-from-plane.jpg', sky:'2024/02/white-cloud-blue-sky.jpg',
  sunset:'2021/05/runway-airport-sunset-sun-light-sky-blue-gradient-yellow-color-cumulus-clouds.jpg',
  onboard:'2018/12/On-Board.jpg', tail:'2019/01/ibom-air-aircraft-tail.jpg', flyer:'2021/01/ibom-flyer-bannerv3.jpg',
  checkin:'2018/12/check-in.jpg', baggage:'2018/12/baggage.jpg', schedule:'2019/01/schedule.jpg',
  updates:'2019/02/Updates.jpg', assist:'2019/02/Assistance.jpg', faq:'2019/02/question-mark-1872634_960_720.jpg',
  bottom:'2023/04/Home-Bottom-Image.jpg', iosabg:'2023/04/Ibom-Air-IOSA-Certification-Slider-bg.jpg',
  uyo:'2018/11/Ibibio-Museum.jpg', abuja:'2018/11/national-assembly.jpg', accra:'2023/09/tourthumb-103111.jpg',
  calabar:'2020/03/Calabar-Bronze-Hands.jpg', enugu:'2020/09/Coal-City-Enugu.jpg', lagos:'2016/08/lagos.jpg',
  ph:'2021/05/Port_Harcourt_Pleasure_Park_-_Talking_a_walk.jpg',
  news1:'2026/11/Ibom-Air-Sustainability-Press-Release-11.20.26-2.webp', news2:'2026/11/BOARD-OF-IBOM-AIR-ANNOUNCES-CHANGES-TO-THE-BOARD-2.webp',
  news3:'2026/11/WhatsApp-Image-2026-10-05-at-1.29.40-AM.jpeg', iosa:'2024/04/IBOM-AIR-IOSA-IATA-MEMBER-300x237.png'
};
for(const k in IMG) IMG[k]=IMG_BASE+IMG[k];
/* Fulcrum inflight magazine covers */
const MAG='https://iafulcrum.com/mag/wp-content/uploads/';
Object.assign(IMG,{mag20:IMG_BASE+'2026/10/20TH-EDITION-FULCRUM-MAGAZINE.png',mag19:MAG+'2026/04/Screenshot-7.png',mag18:MAG+'2026/01/Screenshot-12.png',
  mag17:MAG+'2025/10/Screenshot-5.png',mag16:MAG+'2025/07/Screenshot-24.png',mag15:MAG+'2025/04/IMG_20250429_161601.jpg',
  mag14:MAG+'2025/01/Screenshot-2025-01-03-at-00.33.09.png',mag13:MAG+'2024/08/Screenshot_16-8-2024_112244_.jpeg',mag12:MAG+'2024/08/Screenshot_16-8-2024_105351_.jpeg'});
window.IMG=IMG;

const CITIES=[['QUO','Uyo','Victor Attah Int\'l'],['LOS','Lagos','Murtala Muhammed'],['ABV','Abuja','Nnamdi Azikiwe'],['ACC','Accra','Kotoka Int\'l'],['CBQ','Calabar','Margaret Ekpo'],['ENU','Enugu','Akanu Ibiam'],['PHC','Port Harcourt','Port Harcourt Int\'l']];
window.CITIES=CITIES;
window.cityName=c=>(CITIES.find(x=>x[0]===c)||[c,c])[1];

const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
window.$=$;window.$$=$$;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;window.REDUCE=reduce;

/* data saver: honour the browser's Save-Data hint, or the footer toggle */
let lite=false;try{lite=localStorage.getItem('ibom-lite')==='1'}catch(e){}
if(!lite&&navigator.connection&&navigator.connection.saveData)lite=true;
window.LITE=lite;document.documentElement.classList.toggle('lite',lite);

/* photos: optimised (AVIF/WebP, sized) on Vercel, lazy-loaded, with a fallback to the original */
const OPT=/\.vercel\.app$/.test(location.hostname);
const Q=lite?60:85;
const DPR=Math.min(window.devicePixelRatio||1,2),SIZES=[256,640,1080,1920,2560,3840];
const snap=w=>SIZES.find(x=>x>=w)||3840;
const opt=(src,w)=>OPT?`/_vercel/image?url=${encodeURIComponent(src)}&w=${w}&q=${Q}`:src;
function widthFor(el){
  if(el.dataset.w)return +el.dataset.w;
  if(el.closest('.cine-bg'))return lite?1080:1920;
  if(el.closest('.bfeature,.feature.big,.flyer-band,.post-img,.mega-feature'))return 1080;
  if(el.closest('.bline'))return 256;
  return 640;
}
function load(el){
  const src=IMG[el.dataset.img||el.dataset.src];if(!src||el.dataset.done)return;el.dataset.done=1;
  const url=opt(src,lite?widthFor(el):snap(Math.max(widthFor(el),Math.round(el.getBoundingClientRect().width||0))*DPR));
  if(el.tagName==='IMG'){el.onerror=()=>{el.onerror=null;el.src=src};el.src=url;return}
  const im=new Image();im.onload=()=>el.style.backgroundImage=`url('${url}')`;im.onerror=()=>el.style.backgroundImage=`url('${src}')`;im.src=url;
}
const lazy=('IntersectionObserver' in window)?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){load(e.target);lazy.unobserve(e.target)}}),{rootMargin:'500px 0px'}):null;
function paint(root=document){
  $$('[data-img],img[data-src]',root).forEach(el=>{
    const r=el.getBoundingClientRect();
    if(!lazy||el.closest('.cine-bg,.home-hero')||r.top<innerHeight*1.2)load(el);else lazy.observe(el);
  });
}
window.paint=paint;paint();
window.optImg=(k,w)=>opt(IMG[k],w);

/* toast */
let tt;window.toast=m=>{const t=$('#toast');if(!t)return;t.firstChild.textContent=m;t.classList.add('show');clearTimeout(tt);tt=setTimeout(()=>t.classList.remove('show'),3000)};
document.addEventListener('click',e=>{const a=e.target.closest('.demo-link');if(a){e.preventDefault();toast(a.dataset.msg||'Part of the concept. Not wired up in this demo.')}});
$$('form.demo').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();toast(f.dataset.msg||"Demo only. Nothing is sent or stored.")}));

/* mega menu */
const items=$$('.menu>li.has-mega'),scrim=$('.scrim');let closeT;
function closeAll(){items.forEach(i=>{i.classList.remove('open');i.querySelector('button').setAttribute('aria-expanded','false')});scrim&&scrim.classList.remove('on')}
function open(li){items.forEach(i=>i!==li&&i.classList.remove('open'));li.classList.add('open');li.querySelector('button').setAttribute('aria-expanded','true');scrim&&scrim.classList.add('on')}
items.forEach(li=>{
  const b=li.querySelector('button');
  b.addEventListener('click',()=>li.classList.contains('open')?closeAll():open(li));
  li.addEventListener('mouseenter',()=>{if(matchMedia('(hover:hover)').matches){clearTimeout(closeT);open(li)}});
  li.addEventListener('mouseleave',()=>{if(matchMedia('(hover:hover)').matches){closeT=setTimeout(closeAll,180)}});
});
scrim&&scrim.addEventListener('click',closeAll);
items.forEach(li=>{li.addEventListener('focusout',e=>{if(!li.contains(e.relatedTarget)){li.classList.remove('open');li.querySelector('button').setAttribute('aria-expanded','false');if(!$('.menu>li.open'))scrim&&scrim.classList.remove('on')}});
  li.querySelector('button').addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();open(li);const a=$('.mega a',li);a&&a.focus()}})});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){closeAll();closeDrawer()}});

/* drawer */
const burger=$('.burger'),drawer=$('.drawer');
function closeDrawer(){if(!drawer)return;drawer.classList.remove('open');burger&&burger.setAttribute('aria-expanded','false');scrim&&scrim.classList.remove('on')}
burger&&burger.addEventListener('click',()=>{drawer.classList.add('open');burger.setAttribute('aria-expanded','true');scrim&&scrim.classList.add('on')});
$('.d-close')&&$('.d-close').addEventListener('click',closeDrawer);
scrim&&scrim.addEventListener('click',closeDrawer);

/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
window.observeReveal=root=>$$('.rv',root||document).forEach(el=>io.observe(el));observeReveal();

/* rails */
$$('[data-rail]').forEach(b=>b.addEventListener('click',()=>{const r=document.getElementById(b.dataset.rail);r.scrollBy({left:+b.dataset.dir*r.clientWidth*.8,behavior:'smooth'})}));

/* booking widget */
const iso=d=>{const x=new Date();x.setDate(x.getDate()+d);return x.toISOString().slice(0,10)};window.isoIn=iso;
const opts=(sel)=>CITIES.map(c=>`<option value="${c[0]}"${c[0]===sel?' selected':''}>${c[1]} (${c[0]})</option>`).join('');
$$('[data-cities]').forEach(s=>{s.innerHTML=opts(s.dataset.cities)});
$$('input[type=date][data-in]').forEach(i=>{i.value=iso(+i.dataset.in);i.min=iso(0)});
$$('.bw-tab').forEach(t=>t.addEventListener('click',()=>{const w=t.closest('.bw');$$('.bw-tab',w).forEach(x=>x.setAttribute('aria-selected',x===t));$$('.bw-panel',w).forEach(p=>p.hidden=p.dataset.panel!==t.dataset.tab)}));
$$('.swap').forEach(s=>s.addEventListener('click',()=>{const w=s.closest('.od');const [a,b]=$$('select',w);const v=a.value;a.value=b.value;b.value=v}));
$$('input[name=trip]').forEach(r=>r.addEventListener('change',()=>{const ret=$('#bw-ret');if(ret)ret.closest('.fld').style.opacity=r.value!=='rt'&&r.checked?'.35':'1';const w=r.closest('form')||document;const mn=w.querySelector('.mc-note');mn&&(mn.hidden=!(r.value==='mc'&&r.checked))}));
const fs=$('#flightSearch');
fs&&fs.addEventListener('submit',e=>{e.preventDefault();const f=new FormData(fs);
  if(f.get('from')===f.get('to')){toast('Choose two different cities.');return}
  const q=new URLSearchParams({from:f.get('from'),to:f.get('to'),dep:f.get('dep'),ret:f.get('trip')!=='rt'?'':f.get('ret'),adt:f.get('adt')||1,chd:f.get('chd')||0,inf:f.get('inf')||0,cabin:f.get('cabin')||'Y'});if(f.get('stars'))q.set('stars','1');
  location.href='/book/flights?'+q});
const mf=$('#manageForm');mf&&mf.addEventListener('submit',e=>{e.preventDefault();location.href='/manage-booking/trip'});
const cf=$('#checkinForm');cf&&cf.addEventListener('submit',e=>{e.preventDefault();location.href='/check-in/boarding-pass'});
const sf=$('#statusForm');sf&&sf.addEventListener('submit',e=>{e.preventDefault();location.href='/flight-status?'+new URLSearchParams(new FormData(sf))});

/* travellers popover */
$$('.pax-fld').forEach(fl=>{
  const btn=$('.pax-btn',fl),pop=$('.pax-pop',fl),v=k=>+$(`input[name=${k}]`,fl).value;
  const set=(k,n)=>{$(`input[name=${k}]`,fl).value=n;$(`[data-o=${k}]`,fl).textContent=n};
  function sum(){const a=v('adt'),c=v('chd'),i=v('inf'),cab=$('input[name=cabin]',fl).value;
    const parts=[`${a} adult${a>1?'s':''}`];if(c)parts.push(`${c} child${c>1?'ren':''}`);if(i)parts.push(`${i} infant${i>1?'s':''}`);
    $('[data-pax-sum]',fl).textContent=parts.join(', ')+' · '+(cab==='W'?'Premium':'Economy');
    $$('.stepper button',fl).forEach(b=>{const k=b.dataset.k,d=+b.dataset.d,n=v(k)+d,tot=v('adt')+v('chd')+(k!=='inf'?d:0);
      b.disabled=n<(k==='adt'?1:0)||(k!=='inf'&&d>0&&tot>9)||(k==='inf'&&n>v('adt'))})}
  const open=o=>{pop.hidden=!o;btn.setAttribute('aria-expanded',o);if(o){const f=$('.stepper button[data-d="1"]:not([disabled])',pop);f&&f.focus()}};
  btn.addEventListener('click',()=>open(pop.hidden));
  $('.pax-done',fl).addEventListener('click',()=>{open(false);btn.focus()});
  $$('.stepper button',fl).forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.k;set(k,v(k)+ +b.dataset.d);if(k==='adt'&&v('inf')>v('adt'))set('inf',v('adt'));sum()}));
  $$('[data-cab]',fl).forEach(b=>b.addEventListener('click',()=>{$('input[name=cabin]',fl).value=b.dataset.cab;$$('[data-cab]',fl).forEach(x=>x.classList.toggle('on',x===b));sum()}));
  document.addEventListener('click',e=>{if(!fl.contains(e.target)&&!pop.hidden)open(false)});
  pop.addEventListener('keydown',e=>{if(e.key==='Escape'){open(false);btn.focus()}});
  sum();
});

/* data saver toggle */
$$('[data-lite]').forEach(b=>{b.textContent='Data saver: '+(lite?'On':'Off');b.setAttribute('aria-pressed',lite);b.addEventListener('click',()=>{try{localStorage.setItem('ibom-lite',lite?'0':'1')}catch(e){}location.reload()})});

/* offline boarding pass */
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/sw.js').catch(()=>{});

/* current year */
/* logged-in header (sample session, this tab only) */
let signedIn=false;try{signedIn=sessionStorage.getItem('ibom-in')==='1'}catch(e){}
document.addEventListener('click',e=>{if(e.target.closest('[data-signout]')){try{sessionStorage.removeItem('ibom-in')}catch(x){}}});
if(signedIn){const li=$('.nav-r [data-auth=login]'),cr=$('.nav-r [data-auth=create]');
  if(li){li.outerHTML='<a class="nav-me" href="/ibom-flyer/account" title="Logged in as Ada Okon"><span class="av">AO</span><span class="nm"><b>Ada Okon</b><small><i class="on-dot"></i>Logged in</small></span></a>';cr&&cr.remove();
    const bg=$('.site-header .burger');bg&&bg.insertAdjacentHTML('beforebegin','<a class="nav-me-m" href="/ibom-flyer/account" aria-label="My account"><span class="av">AO</span></a>');
    const dc=$('.drawer .d-cta > div');dc&&(dc.innerHTML='<a class="btn btn-line" href="/ibom-flyer/account">My account</a><a class="btn btn-green" href="/account/login" data-signout>Sign out</a>');}}
$$('[data-curyear]').forEach(e=>e.textContent=new Date().getFullYear());
})();
