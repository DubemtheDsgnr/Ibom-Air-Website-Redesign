/* Ibom Air concept — homepage + story + film */
(function(){
const $=window.$,$$=window.$$,reduce=window.REDUCE;

/* changing hero */
const hero=$('.home-hero');
if(hero){
  const scenes=$$('.hh-scene'),slides=$$('.hh-win .slide'),tabs=$$('.hh-tabs button'),jw=$('.hh-jetwrap'),chip=$('.hh-chip');
  const CHIPS=[['Now boarding','QI · Uyo → Lagos','Gate 2 · On time'],['New route','QI · Uyo → Accra','Kotoka Terminal 3'],['Certified','IOSA · IATA member','Independently audited'],['Ibom Flyer','+1,850 gold stars','Uyo → Lagos, Economy']];
  const TEMP=['Uyo · 29°','Accra · 31°','FL 330 · −45°','Lagos · 30°'];
  const DUR=7000;let cur=0,timer,first=true;hero.style.setProperty('--dur',DUR+'ms');
  function go(i){
    const prev=cur;cur=(i+scenes.length)%scenes.length;
    scenes.forEach((s,k)=>s.classList.toggle('on',k===cur));
    slides.forEach((s,k)=>{s.classList.toggle('prev',k===prev&&k!==cur);s.classList.toggle('on',k===cur)});
    tabs.forEach((t,k)=>{t.classList.remove('on');t.classList.toggle('seen',k<cur);t.setAttribute('aria-selected',k===cur)});
    void tabs[cur].offsetWidth;tabs[cur].classList.add('on');
    hero.dataset.scene=cur;$$('.hh-bg').forEach((b,k)=>b.classList.toggle('on',k===cur));
    if(!first){
      jw.classList.add('out');chip.classList.add('swap');
      setTimeout(()=>{jw.classList.remove('out');jw.classList.add('pre');const c=CHIPS[cur];$('#chipK').textContent=c[0];$('#chipT').textContent=c[1];$('#chipS').textContent=c[2];$('#hhTemp').textContent=TEMP[cur];void jw.offsetWidth;jw.classList.remove('pre');chip.classList.remove('swap')},650);
    }
    first=false;clearTimeout(timer);if(!reduce)timer=setTimeout(()=>go(cur+1),DUR);
  }
  tabs.forEach((t,i)=>t.addEventListener('click',()=>go(i)));
  const vis=$('.hh-visual');
  [vis,$('.hh-copy')].forEach(el=>{el.addEventListener('mouseenter',()=>{hero.classList.add('paused');clearTimeout(timer)});el.addEventListener('mouseleave',()=>{hero.classList.remove('paused');clearTimeout(timer);if(!reduce)timer=setTimeout(()=>go(cur+1),2500)})});
  go(0);
  addEventListener('scroll',()=>{const y=Math.min(scrollY,700);vis.style.transform=`translateY(${y*.06}px)`},{passive:true});
}

/* story map */
const ss=$('#storySvg');
if(ss){
  const prj=(lon,lat)=>[110+(lon+0.5)*95,70+(9.6-lat)*112];
  const C={UYO:[7.93,5.03],LOS:[3.4,6.45],ABV:[7.4,9.07],CBQ:[8.32,4.95],ENU:[7.5,6.45],PHC:[7.0,4.8],ACC:[-0.19,5.6]};
  const NM={UYO:'Uyo',LOS:'Lagos',ABV:'Abuja',CBQ:'Calabar',ENU:'Enugu',PHC:'Port Harcourt',ACC:'Accra'};
  const LBL={UYO:[0,44,'middle'],LOS:[0,-22,'middle'],ABV:[0,-22,'middle'],CBQ:[16,24,'start'],ENU:[-18,5,'end'],PHC:[-14,30,'end'],ACC:[0,-22,'middle']};
  const STEP={UYO:0,LOS:1,ABV:1,CBQ:2,ENU:2,PHC:2,ACC:3};
  const U=prj(...C.UYO);
  let svg=`<defs><pattern id="sd" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="rgba(255,255,255,.12)"/></pattern></defs><rect x="60" y="-60" width="1040" height="760" fill="url(#sd)"/>
  <path d="M60 640 C200 655 360 560 527 568 C680 575 760 650 870 664 C930 672 960 650 1100 655" fill="none" stroke="rgba(255,255,255,.3)" stroke-width="2.5"/>
  <text x="540" y="660" font-family="Inter,sans-serif" font-style="italic" font-weight="300" font-size="22" fill="rgba(255,255,255,.55)">Gulf of Guinea</text>`;
  Object.keys(C).forEach(k=>{if(k==='UYO')return;const p=prj(...C[k]);const mx=(U[0]+p[0])/2,my=(U[1]+p[1])/2,dd=Math.hypot(p[0]-U[0],p[1]-U[1]);const f=k==='ACC'?0.45:0.3;svg+=`<path class="map-route" data-k="${k}" d="M${U[0]},${U[1]} Q${mx},${my-dd*f} ${p[0]},${p[1]}"/>`});
  Object.keys(C).forEach(k=>{const p=prj(...C[k]),l=LBL[k],u=k==='UYO';svg+=`<g class="map-city" data-k="${k}" transform="translate(${p[0]} ${p[1]})"><circle class="halo" r="0" fill="none" stroke="${u?'#fff':'#F17012'}" stroke-width="2" opacity=".6"/><circle r="${u?11:7}" fill="${u?'#fff':'#F17012'}"/><text x="${l[0]}" y="${l[1]}" text-anchor="${l[2]}">${NM[k]}</text></g>`});
  svg+=`<g id="mapPlane"><circle r="7" fill="#fff"/><circle r="14" fill="none" stroke="#fff" opacity=".4"/></g>`;
  ss.innerHTML=svg;
  const routes=$$('.map-route',ss);routes.forEach(r=>{const L=r.getTotalLength();r.dataset.len=L;r.style.strokeDasharray=L;r.style.strokeDashoffset=L});
  const mp=$('#mapPlane');let anim=null;
  function setStep(s){
    $$('.map-city',ss).forEach(g=>{const on=STEP[g.dataset.k]<=s;g.style.opacity=on?1:.25;g.querySelector('.halo').setAttribute('r',on&&STEP[g.dataset.k]===s?24:0)});
    routes.forEach(r=>{r.style.strokeDashoffset=STEP[r.dataset.k]<=s?0:r.dataset.len});
    const cr=routes.filter(r=>STEP[r.dataset.k]===s);cancelAnimationFrame(anim);
    if(!cr.length){mp.setAttribute('transform',`translate(${U[0]} ${U[1]})`);return}
    const t0=performance.now();(function f(n){const k=Math.floor((n-t0)/2600),r=cr[k%cr.length],L=+r.dataset.len,p=((n-t0)%2600)/2600;const q=r.getPointAtLength(L*(1-Math.pow(1-p,2)));mp.setAttribute('transform',`translate(${q.x} ${q.y})`);anim=requestAnimationFrame(f)})(t0);
  }
  setStep(0);
  const chaps=$$('.chap');
  const so=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){chaps.forEach(c=>c.classList.toggle('active',c===e.target));setStep(+e.target.dataset.step);$('#mapYear').textContent=e.target.dataset.year;$('#mapCap').textContent=e.target.dataset.cap}}),{rootMargin:'-45% 0px -45% 0px'});
  chaps.forEach(c=>so.observe(c));
}

/* film */
const host=$('#filmHost'),box=$('#filmBox');
if(host&&window.IbomFilm){
  window.IBOM_ASSETS={clouds:IMG.clouds,fleet:IMG.fleet,onboard:IMG.onboard,sunset:IMG.sunset,jet:IMG.jet,logo:'/assets/img/logo.png',logoLight:'/assets/img/logo-light.png'};
  const film=IbomFilm.mount(host);
  const fit=()=>host.style.transform=`scale(${box.clientWidth/1920})`;fit();addEventListener('resize',fit);
  let playing=!reduce,ft=0,last=null,visible=false;
  new IntersectionObserver(es=>visible=es[0].isIntersecting,{threshold:.2}).observe(box);
  const icon=$('#filmIcon'),PAUSE=icon.innerHTML,PLAY='<path d="M4 2l12 7-12 7z" fill="#005337"/>';
  const ui=()=>{icon.innerHTML=playing?PAUSE:PLAY;$('#filmPlay').setAttribute('aria-label',playing?'Pause':'Play')};ui();
  $('#filmPlay').onclick=()=>{playing=!playing;ui()};
  $('#filmBar').onclick=e=>{const r=e.currentTarget.getBoundingClientRect();ft=(e.clientX-r.left)/r.width*film.DUR;film.render(ft)};
  film.render(reduce?25:0);
  (function loop(n){if(last!=null&&playing&&visible){ft=(ft+(n-last)/1000)%film.DUR;film.render(ft)}last=n;$('#filmProg').style.width=(ft/film.DUR*100)+'%';requestAnimationFrame(loop)})(performance.now());
}
})();
