/* Ibom Air site search: build-time index, client-side ranking, keyboard friendly. Opens with the search button or "/". */
(()=>{
let idx=null,dlg=null,sel=-1,last=null;
const QUICK=[['Book a flight','/book'],['Online check-in','/check-in'],['Baggage','/travel-information/baggage'],['Manage booking','/manage-booking'],['Flight status','/flight-status'],['Accra','/destinations/accra']];
const t=k=>window.IBOM_I18N?window.IBOM_I18N.t(k):k;
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
async function load(){if(idx)return idx;const r=await fetch('/assets/search-index.json',{cache:'no-cache'});idx=(await r.json()).map(p=>({...p,_t:norm(p.t),_h:norm(p.h.join(' ')),_d:norm(p.d),_x:norm(p.x)}));return idx}
function score(p,words){let s=0;for(const w of words){let hit=0;
  if(p._t.includes(w)){s+=p._t.startsWith(w)?14:10;hit=1}
  if(p._h.includes(w)){s+=6;hit=1}
  if(p._d.includes(w)){s+=4;hit=1}
  if(p._x.includes(w)){s+=Math.min(3,p._x.split(w).length-1);hit=1}
  if(!hit)return 0}
  return s}
function snippet(p,words){const x=p.x;const lx=norm(x);let i=-1;for(const w of words){i=lx.indexOf(w);if(i>=0)break}
  if(i<0)return esc(p.d||x.slice(0,140));const a=Math.max(0,i-60),b=Math.min(x.length,i+110);let s=(a?'…':'')+x.slice(a,b)+(b<x.length?'…':'');
  s=esc(s);for(const w of words){if(w.length<2)continue;s=s.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>')}return s}
function render(q){
  const list=dlg.querySelector('.sr-list'),words=norm(q).split(/\s+/).filter(Boolean);sel=-1;
  if(!words.length){list.innerHTML=`<p class="sr-h">${t('Popular')}</p>`+QUICK.map(([n,u])=>`<a class="sr-it" href="${u}"><b>${esc(t(n))}</b><small>${u}</small></a>`).join('');return}
  const res=idx.map(p=>[score(p,words),p]).filter(r=>r[0]>0).sort((a,b)=>b[0]-a[0]).slice(0,8);
  list.innerHTML=res.length?res.map(([,p])=>`<a class="sr-it" href="${p.u}"><b>${esc(p.t)}</b><span>${snippet(p,words)}</span><small>${p.u}</small></a>`).join(''):`<p class="sr-empty">${t('No results')} · “${esc(q)}”</p>`;
}
function move(d){const its=[...dlg.querySelectorAll('.sr-it')];if(!its.length)return;sel=(sel+d+its.length)%its.length;its.forEach((a,i)=>a.classList.toggle('on',i===sel));its[sel].scrollIntoView({block:'nearest'})}
async function open(from){
  last=from||document.activeElement;
  if(!dlg){dlg=document.createElement('div');dlg.className='sr-dlg';dlg.innerHTML=`<div class="sr-scrim" data-sr-close></div><div class="sr-box" role="dialog" aria-modal="true" aria-label="${t('Search the site')}">
    <div class="sr-in"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input type="search" placeholder="${t('Search the site')}" aria-label="${t('Search the site')}" autocomplete="off"><kbd>Esc</kbd></div>
    <div class="sr-list" role="list"></div></div>`;document.body.appendChild(dlg);
    const inp=dlg.querySelector('input');
    inp.addEventListener('input',()=>render(inp.value));
    inp.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();move(1)}else if(e.key==='ArrowUp'){e.preventDefault();move(-1)}else if(e.key==='Enter'){const a=dlg.querySelector('.sr-it.on')||dlg.querySelector('.sr-it');if(a){e.preventDefault();location.href=a.getAttribute('href')}}});
    dlg.addEventListener('click',e=>{if(e.target.closest('[data-sr-close]'))close()});
  }
  dlg.hidden=false;document.body.style.overflow='hidden';const inp=dlg.querySelector('input');inp.value='';
  try{await load()}catch(e){dlg.querySelector('.sr-list').innerHTML=`<p class="sr-empty">Search couldn’t load. Check your connection.</p>`;return}
  render('');inp.focus();
}
function close(){if(!dlg||dlg.hidden)return;dlg.hidden=true;document.body.style.overflow='';last&&last.focus&&last.focus()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-search-open]');if(b){e.preventDefault();const d=document.querySelector('.drawer.open');if(d){const x=document.querySelector('.d-close');x&&x.click()}open(b)}});
document.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)&&!e.ctrlKey&&!e.metaKey){e.preventDefault();open()}});
window.IBOM_SEARCH={open,close};
})();
