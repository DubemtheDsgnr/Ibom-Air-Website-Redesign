/* Ibom Air: language and currency.
   Translates the interface (navigation, buttons, forms, booking, check-in, member app) into 10 languages.
   Each language lives in /assets/i18n/<code>.json and loads only when chosen.
   Long policy and blog text stays in English. Prices convert at indicative CBN rates; bookings are charged in naira. */
(()=>{
const LANGS=[
  // [code, native name, short label, group, direction]
  ['en','English','EN','africa'],['ha','Hausa','HA','africa'],['ig','Igbo','IG','africa'],['yo','Yorùbá','YO','africa'],
  ['fr','Français','FR','world'],['es','Español','ES','world'],['pt','Português','PT','world'],['de','Deutsch','DE','world'],['ar','العربية','AR','world','rtl'],['zh','中文','中','world']];
/* naira per unit: CBN official selling rates, 7–11 December 2026 (GHS: reference rate, 2 December 2026) */
const CURS=[['NGN','Nigerian naira','₦',1],['USD','US dollar','$',1396.49],['EUR','Euro','€',1510.45],['GBP','British pound','£',1802.54],
  ['CNY','Chinese yuan','¥',209.02],['AED','UAE dirham','AED ',377.81],['GHS','Ghana cedi','GH₵',115.6],['XOF','West African CFA franc','CFA ',2.31]];
const RATE=Object.fromEntries(CURS.map(c=>[c[0],c[3]])),SYM=Object.fromEntries(CURS.map(c=>[c[0],c[2]]));
const RATE_NOTE='Central Bank of Nigeria rates, December 2026';
let lang='en',cur='NGN';
try{lang=localStorage.getItem('ibom-lang')||'en';cur=localStorage.getItem('ibom-cur')||'NGN'}catch(e){}
if(!LANGS.some(l=>l[0]===lang))lang='en';if(!RATE[cur])cur='NGN';
const L=LANGS.find(l=>l[0]===lang);
document.documentElement.lang=lang;
document.documentElement.dir=L[4]==='rtl'?'rtl':'ltr';
let D={};

/* text with numbers, per language */
const PAT=[
 [/^Departs in (\d+) days$/,{ha:'Tashi cikin kwanaki $1',ig:'Ọpụpụ n’ụbọchị $1',yo:'Ìlọ ní ọjọ́ $1',fr:'Départ dans $1 jours',es:'Sale en $1 días',pt:'Parte em $1 dias',de:'Abflug in $1 Tagen',ar:'المغادرة بعد $1 أيام',zh:'$1 天后出发'}],
 [/^Delayed (\d+) min$/,{ha:'An jinkirta minti $1',ig:'Egbuola nkeji $1',yo:'Ó pẹ́ ìṣẹ́jú $1',fr:'Retard de $1 min',es:'Retraso de $1 min',pt:'Atraso de $1 min',de:'$1 Min. verspätet',ar:'تأخير $1 دقيقة',zh:'延误 $1 分钟'}],
 [/^([\d,]+) of ([\d,]+) tier stars this year$/,{ha:'$1 cikin $2 taurarin mataki a bana',ig:'$1 n’ime $2 kpakpando ọkwa n’afọ a',yo:'$1 nínú $2 ìràwọ̀ ìpele lọ́dún yìí',fr:'$1 sur $2 étoiles de niveau cette année',es:'$1 de $2 estrellas de nivel este año',pt:'$1 de $2 estrelas de nível este ano',de:'$1 von $2 Stufensternen dieses Jahr',ar:'$1 من $2 نجمة مستوى هذا العام',zh:'今年已获 $1 / $2 等级星'}],
 [/^Your trip · (\d+) adults? · (.*)$/,{ha:'Tafiyarka · manya $1 · $2',ig:'Njem gị · ndị okenye $1 · $2',yo:'Ìrìn àjò rẹ · àgbà $1 · $2',fr:'Votre voyage · $1 adulte(s) · $2',es:'Tu viaje · $1 adulto(s) · $2',pt:'Sua viagem · $1 adulto(s) · $2',de:'Ihre Reise · $1 Erw. · $2',ar:'رحلتك · $1 بالغ · $2',zh:'您的行程 · $1 位成人 · $2'}],
 [/^Passenger (\d+)/,{ha:'Fasinja $1',ig:'Onye njem $1',yo:'Èrò $1',fr:'Passager $1',es:'Pasajero $1',pt:'Passageiro $1',de:'Passagier $1',ar:'الراكب $1',zh:'乘客 $1'}],
 [/ · Scheduled /,{ha:' · An tsara ',ig:' · Ahaziri ',yo:' · A ṣètò ',fr:' · Prévu ',es:' · Programado ',pt:' · Programado ',de:' · Planmäßig ',ar:' · مجدولة ',zh:' · 计划 '}],
 [/ · Expected /,{ha:' · Ana sa ran ',ig:' · A na-atụ anya ',yo:' · A retí ',fr:' · Estimé ',es:' · Estimado ',pt:' · Previsto ',de:' · Erwartet ',ar:' · متوقعة ',zh:' · 预计 '}],
 [/^or ([\d,]+) stars \+ taxes$/,{ha:'ko taurari $1 + haraji',ig:'ma ọ bụ kpakpando $1 + ụtụ',yo:'tàbí ìràwọ̀ $1 + owó orí',fr:'ou $1 étoiles + taxes',es:'o $1 estrellas + impuestos',pt:'ou $1 estrelas + taxas',de:'oder $1 Sterne + Steuern',ar:'أو $1 نجمة + الضرائب',zh:'或 $1 颗星 + 税费'}],
 [/^Seat changed to (\w+)\.$/,{ha:'An canza kujera zuwa $1.',ig:'Agbanweela oche ka ọ bụrụ $1.',yo:'A ti yí ìjókòó sí $1.',fr:'Siège changé : $1.',es:'Asiento cambiado a $1.',pt:'Assento alterado para $1.',de:'Sitz geändert auf $1.',ar:'تم تغيير المقعد إلى $1.',zh:'座位已改为 $1。'}],
 [/^Booking ([A-Z0-9]{6})$/,{ha:'Tikiti $1',ig:'Ntinye $1',yo:'Ìfiṣura $1',fr:'Réservation $1',es:'Reserva $1',pt:'Reserva $1',de:'Buchung $1',ar:'الحجز $1',zh:'预订 $1'}],
 [/^(.*) each$/,{ha:'$1 kowanne',ig:'$1 nke ọ bụla',yo:'$1 ọ̀kọ̀ọ̀kan',fr:'$1 chacun',es:'$1 cada uno',pt:'$1 cada',de:'je $1',ar:'$1 لكل واحدة',zh:'每件 $1'}],
];
function patt(s){if(lang==='en')return null;let o=s,ch=false;if(o.includes(' · ')&&/Economy|Premium/.test(o)){for(const k of ['Premium Economy','Economy Flex','Economy Discount','Economy']){if(D[k]&&o.includes(k)){o=o.split(k).join(D[k]);ch=true}}}for(const [re,v] of PAT){if(v[lang]&&re.test(o)){o=o.replace(re,v[lang]);ch=true}}return ch?o:null}


/* dates & weekdays in the chosen language */
const MON={Jan:0,Feb:1,Mar:2,Apr:3,May:4,Jun:5,Jul:6,Aug:7,Sep:8,Oct:9,Nov:10,Dec:11},WD={Sun:0,Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6};
const LOC={zh:'zh-CN',ar:'ar-EG-u-nu-latn',pt:'pt-BR'}[lang]||lang;
const fmt=(o)=>{try{return new Intl.DateTimeFormat(LOC,o)}catch(e){return null}};
const F={wd:fmt({weekday:'short'}),dm:fmt({day:'numeric',month:'short'}),dmy:fmt({day:'numeric',month:'short',year:'numeric'}),wdm:fmt({weekday:'short',day:'numeric',month:'short'}),wdmy:fmt({weekday:'short',day:'numeric',month:'short',year:'numeric'})};
const localOK=F.wd&&F.wd.resolvedOptions().locale.split('-')[0]===lang;
const NAMES={
 ha:{m:['Jan','Fab','Mar','Afi','May','Yun','Yul','Agu','Sat','Okt','Nuw','Dis'],w:['Lah','Lit','Tal','Lar','Alh','Jum','Asa']},
 yo:{m:['Ṣẹ́rẹ́','Èrèlè','Ẹrẹ̀nà','Ìgbé','Ẹ̀bibi','Òkúdu','Agẹmọ','Ògún','Owewe','Ọ̀wàrà','Bélú','Ọ̀pẹ̀'],w:['Àìkú','Ajé','Ìsẹ́gun','Ọjọ́rú','Ọjọ́bọ','Ẹtì','Àbámẹ́ta']},
 ig:{m:['Jen','Feb','Maa','Epr','Mee','Juu','Jul','Ọgọ','Sep','Ọkt','Nov','Dis'],w:['Ụka','Mọn','Tiu','Wen','Tọọ','Fraị','Sat']}};
const OWN=!localOK&&NAMES[lang];
const ownFmt=(x,wd,y)=>(wd?OWN.w[x.getDay()]+' ':'')+x.getDate()+' '+OWN.m[x.getMonth()]+(y?' '+x.getFullYear():'');
function pickYear(d,m,wd){const base=new Date().getFullYear();for(const y of [base,base+1,base-1]){const x=new Date(y,m,d);if(wd==null||x.getDay()===wd)return y}return base}
const DRE=/^(?:(Sun|Mon|Tue|Wed|Thu|Fri|Sat),? )?(?:(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{1,2}))(?:,? (\d{4}))?$/;
function dates(s){
  if(lang==='en'||(!localOK&&!OWN))return null;
  if(WD[s]!=null){const x=new Date(2026,10,1+((WD[s]-0+7)%7));return OWN?OWN.w[x.getDay()]:F.wd.format(x)}
  const m=s.match(DRE);
  if(!m){if(!/\d{1,2} (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b/.test(s))return null;let ch=false;
    const o=s.replace(/\b(?:(Sun|Mon|Tue|Wed|Thu|Fri|Sat) )?(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)(?: (\d{4}))?\b/g,(z,w,d,mo,y)=>{const r=dates(z);if(r){ch=true;return r}return z});return ch?o:null}
  const wd=m[1]!=null?WD[m[1]]:null,day=+(m[2]||m[5]),mon=MON[m[3]||m[4]],yr=m[6]?+m[6]:pickYear(day,mon,wd);
  const x=new Date(yr,mon,day);if(OWN)return ownFmt(x,wd!=null,!!m[6]);const f=m[6]?(wd!=null?F.wdmy:F.dmy):(wd!=null?F.wdm:F.dm);return f.format(x)}
const CITY={ha:{},ig:{},yo:{Lagos:'Èkó'},fr:{},es:{},pt:{},de:{},ar:{Uyo:'أويو',Lagos:'لاغوس',Abuja:'أبوجا',Accra:'أكرا',Calabar:'كالابار',Enugu:'إينوغو','Port Harcourt':'بورت هاركورت'},zh:{Uyo:'乌约',Lagos:'拉各斯',Abuja:'阿布贾',Accra:'阿克拉',Calabar:'卡拉巴尔',Enugu:'埃努古','Port Harcourt':'哈科特港'}};
const TO={ha:'$1 zuwa $2',ig:'$1 gaa $2',yo:'$1 sí $2',fr:'$1 → $2',es:'$1 a $2',pt:'$1 para $2',de:'$1 nach $2',ar:'$1 إلى $2',zh:'$1 至 $2'};
const CRE=/^(Uyo|Lagos|Abuja|Accra|Calabar|Enugu|Port Harcourt) to (Uyo|Lagos|Abuja|Accra|Calabar|Enugu|Port Harcourt)$/;
function route2(s){if(lang==='en')return null;const cm=s.match(/^(Uyo|Lagos|Abuja|Accra|Calabar|Enugu|Port Harcourt),$/);if(cm){const c=(CITY[lang]||{})[cm[1]];return c?c+(lang==='zh'?'，':'،'):null}const m=s.match(CRE);if(!m)return null;const c=CITY[lang]||{};return TO[lang].replace('$1',c[m[1]]||m[1]).replace('$2',c[m[2]]||m[2])}
/* ---------- translator ---------- */
const SKIP=new Set(['SCRIPT','STYLE','SVG','TEXTAREA','CODE','NOSCRIPT','TEMPLATE']);
function tr(s){if(lang==='en')return null;const k=s.trim();if(!k)return null;let v=D[k];if(!v&&/^[a-z]/.test(k)){const c=D[k[0].toUpperCase()+k.slice(1)];if(c)v=/^[A-ZÀ-Ý]/.test(c)?c[0].toLowerCase()+c.slice(1):c}if(!v)return null;return s.replace(k,v)}
const money=new Intl.NumberFormat('en-GB',{maximumFractionDigits:0});
function conv(s){if(cur==='NGN'||s.indexOf('₦')<0)return null;let ch=false;
  const o=s.replace(/₦\s?([\d,]+)/g,(m,n)=>{const v=+n.replace(/,/g,'')/RATE[cur];if(!isFinite(v))return m;ch=true;const x='≈'+SYM[cur]+(v===0?'0':v<10?v.toFixed(2):money.format(Math.round(v)));return document.documentElement.dir==='rtl'?'\u2066'+x+'\u2069':x});return ch?o:null}
function doText(n){if(n.__ia)return;let v=n.nodeValue,t=tr(v);if(t!==null)v=t;else{const k=v.trim();const pt=patt(k)??dates(k)??route2(k);if(pt!==null)v=v.replace(k,pt)}const c=conv(v);if(c!==null)v=c;if(v!==n.nodeValue){n.__ia=1;n.nodeValue=v}}
function doEl(el){for(const a of['placeholder','aria-label','title']){const v=el.getAttribute&&el.getAttribute(a);if(v){const t=tr(v);if(t!==null)el.setAttribute(a,t)}}}
function walk(root){
  if(root.nodeType===3){if(!root.parentElement||!SKIP.has(root.parentElement.tagName))doText(root);return}
  if(root.nodeType!==1||SKIP.has(root.tagName)||root.closest&&root.closest('[data-no-i18n]'))return;
  doEl(root);
  if(lang!=='en'&&root.querySelectorAll){const hs=[...root.querySelectorAll('h1,h2,h3,.display')];if(root.matches&&root.matches('h1,h2,h3,.display'))hs.push(root);
    hs.forEach(h=>{if(h.__ih||!h.querySelector('em'))return;const full=h.textContent.replace(/\s+/g,' ').trim();const v=D[full];if(v){h.__ih=1;h.textContent=v}})}
  const tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT,{acceptNode:x=>x.nodeType===1?(SKIP.has(x.tagName)||x.hasAttribute('data-no-i18n')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_SKIP):NodeFilter.FILTER_ACCEPT});
  root.querySelectorAll&&root.querySelectorAll('[placeholder],[aria-label],[title]').forEach(doEl);
  let x;while((x=tw.nextNode()))doText(x);
}
const T=k=>D[k]||k;
const active=lang!=='en'||cur!=='NGN';
if(active)document.documentElement.classList.add('i18n-wait');
const ready=lang==='en'?Promise.resolve():fetch('/assets/i18n/'+lang+'.json',{cache:'no-cache'}).then(r=>r.ok?r.json():{}).then(j=>{D=j}).catch(()=>{});
function run(){
  if(active){
    const t=document.title.split(' · ');const tt=tr(t[0]);if(tt!==null){t[0]=tt;document.title=t.join(' · ')}
    walk(document.body);
    new MutationObserver(ms=>{for(const m of ms){if(m.type==='characterData'){m.target.__ia=0;doText(m.target)}else m.addedNodes.forEach(walk)}}).observe(document.body,{childList:true,subtree:true,characterData:true});
  }
  document.documentElement.classList.remove('i18n-wait');
  picker();
}
setTimeout(()=>document.documentElement.classList.remove('i18n-wait'),1500);

/* ---------- picker ---------- */
function label(){return L[2]+' · '+SYM[cur].trim()}
function panelHTML(){
  const opt=([k,n])=>`<label class="lc-o"><input type="radio" name="lc-lang" value="${k}"${k===lang?' checked':''}><span lang="${k}">${n}</span></label>`;
  return `<div class="lc-h"><b>${T('Language & currency')}</b><button class="lc-x" data-lc-close aria-label="${T('Close')}">×</button></div>
  <fieldset class="lc-g" data-no-i18n><legend>${T('Language')}</legend>
    <p class="lc-sub">Nigeria</p><div class="lc-grid">${LANGS.filter(l=>l[3]==='africa').map(opt).join('')}</div>
    <p class="lc-sub">International</p><div class="lc-grid">${LANGS.filter(l=>l[3]==='world').map(opt).join('')}</div></fieldset>
  <fieldset class="lc-g" data-no-i18n><legend>${T('Currency')}</legend><div class="lc-grid">${CURS.map(([k,n,s])=>`<label class="lc-o" title="${n}"><input type="radio" name="lc-cur" value="${k}"${k===cur?' checked':''}><span><b>${s.trim()}</b> ${k}</span></label>`).join('')}</div></fieldset>
  <p class="lc-note" data-no-i18n dir="ltr" lang="en">Menus, buttons and booking are translated; policy and blog articles stay in English. Other currencies are approximate (${RATE_NOTE}); bookings are charged in naira.</p>
  <button class="lc-apply" data-lc-apply>${T('Apply')}</button>`;
}
function picker(){
  document.querySelectorAll('[data-lang-label]').forEach(e=>e.textContent=label());
  let pane=null,opener=null;
  function close(){if(pane){pane.remove();pane=null;document.removeEventListener('keydown',esc);opener&&opener.setAttribute('aria-expanded','false');opener&&opener.focus()}}
  function esc(e){if(e.key==='Escape')close()}
  function open(btn){
    if(pane){close();return}
    opener=btn;btn.setAttribute('aria-expanded','true');
    pane=document.createElement('div');pane.className='lc-pane';pane.setAttribute('role','dialog');pane.setAttribute('aria-label','Language & currency');pane.innerHTML=panelHTML();
    document.body.appendChild(pane);
    const r=btn.getBoundingClientRect();const w=Math.min(380,innerWidth-24);
    if(innerWidth<=680){pane.classList.add('sheet')}else{pane.style.top=(r.bottom+10+scrollY)+'px';const left=document.documentElement.dir==='rtl'?r.left:r.right-w;pane.style.left=Math.max(12,Math.min(innerWidth-w-12,left))+'px'}
    pane.querySelector('input:checked').focus();
    pane.addEventListener('click',e=>{
      if(e.target.closest('[data-lc-close]'))close();
      if(e.target.closest('[data-lc-apply]')){const l=pane.querySelector('[name=lc-lang]:checked').value,c=pane.querySelector('[name=lc-cur]:checked').value;
        try{localStorage.setItem('ibom-lang',l);localStorage.setItem('ibom-cur',c)}catch(x){}location.reload()}
    });
    setTimeout(()=>document.addEventListener('click',function out(e){if(pane&&!pane.contains(e.target)&&!btn.contains(e.target)){close();document.removeEventListener('click',out)}}),0);
    document.addEventListener('keydown',esc);
  }
  document.querySelectorAll('[data-lang-open]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();open(b)}));
}
window.IBOM_I18N={lang,cur,rate:RATE,t:T};
const start=()=>ready.then(run);
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
