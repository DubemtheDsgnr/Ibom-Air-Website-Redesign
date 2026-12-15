/* Ibom Air concept: homepage + story + film */
(function(){
const $=window.$,$$=window.$$,reduce=window.REDUCE;

/* changing hero */
const hero=$('.home-hero');
if(hero){
  const scenes=$$('.hh-scene'),bgs=$$('.hh-bg'),dots=$$('.hh-dots button[role=tab]');let paused=reduce;const pb=$('.hh-pause');
  const DUR=7000;let cur=0,timer;
  function go(i){
    cur=(i+scenes.length)%scenes.length;
    scenes.forEach((s,k)=>s.classList.toggle('on',k===cur));
    bgs.forEach((b,k)=>b.classList.toggle('on',k===cur));
    dots.forEach((d,k)=>{d.classList.toggle('on',k===cur);d.setAttribute('aria-selected',k===cur)});
    hero.dataset.scene=cur;clearTimeout(timer);if(!paused)timer=setTimeout(()=>go(cur+1),DUR);
  }
  dots.forEach((d,i)=>d.addEventListener('click',()=>go(i)));
  const copy=$('.hh-copy');
  copy.addEventListener('mouseenter',()=>clearTimeout(timer));
  copy.addEventListener('mouseleave',()=>{clearTimeout(timer);if(!paused)timer=setTimeout(()=>go(cur+1),2500)});
  const PAUSE=pb.innerHTML,PLAY='<svg viewBox="0 0 12 12"><path d="M3 1l8 5-8 5z"/></svg>';
  const pui=()=>{pb.innerHTML=paused?PLAY:PAUSE;pb.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow')};pui();
  pb.addEventListener('click',()=>{paused=!paused;pui();clearTimeout(timer);if(!paused)timer=setTimeout(()=>go(cur+1),2500)});
  go(0);
}

/* story map: full-width animated tour. The plane flies each route; on landing the city pops up with its details. */
const ss=$('#storySvg'),stage=$('#storyStage');
if(ss&&stage){
  const prj=(lon,lat)=>[110+(lon+0.5)*95,70+(9.6-lat)*112];
  const C={UYO:[7.93,5.03],LOS:[3.4,6.45],ABV:[7.4,9.07],PHC:[7.0,4.8],ENU:[7.5,6.45],CBQ:[8.32,4.95],ACC:[-0.19,5.6]};
  const NM={UYO:'Uyo',LOS:'Lagos',ABV:'Abuja',CBQ:'Calabar',ENU:'Enugu',PHC:'Port Harcourt',ACC:'Accra'};
  const LBL={UYO:[0,46,'middle'],LOS:[0,-24,'middle'],ABV:[0,-24,'middle'],CBQ:[18,26,'start'],ENU:[-20,6,'end'],PHC:[-16,32,'end'],ACC:[0,-24,'middle']};
  const SEQ=['UYO','LOS','ABV','PHC','ENU','CBQ','ACC'];
  const U=prj(...C.UYO);
  let svg=`<defs><pattern id="sd" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="rgba(255,255,255,.11)"/></pattern>
    <radialGradient id="sg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#F17012" stop-opacity=".55"/><stop offset="1" stop-color="#F17012" stop-opacity="0"/></radialGradient></defs>
  <rect x="-160" y="-80" width="1460" height="820" fill="url(#sd)"/>
  <path d="M-160 640 C60 650 260 575 527 568 C680 575 760 650 870 664 C930 672 1000 640 1300 650" fill="none" stroke="rgba(255,255,255,.28)" stroke-width="2.5"/>
  <text x="520" y="700" class="sea">Gulf of Guinea</text><text x="640" y="240" class="land">NIGERIA</text><text x="-60" y="430" class="land">GHANA</text><text x="1060" y="420" class="land">CAMEROON</text>`;
  SEQ.slice(1).forEach(k=>{const p=prj(...C[k]);const mx=(U[0]+p[0])/2,my=(U[1]+p[1])/2,dd=Math.hypot(p[0]-U[0],p[1]-U[1]);const f=k==='ACC'?0.42:(dd<160?0.55:0.3);
    svg+=`<path class="map-route" data-k="${k}" d="M${U[0]},${U[1]} Q${mx},${my-dd*f} ${p[0]},${p[1]}"/>`});
  SEQ.forEach(k=>{const p=prj(...C[k]),l=LBL[k],u=k==='UYO';svg+=`<g class="map-city${u?' home':''}" data-k="${k}" transform="translate(${p[0]} ${p[1]})"><circle class="glow" r="46" fill="url(#sg)"/><circle class="halo" r="${u?22:16}" fill="none" stroke="${u?'#fff':'#F17012'}" stroke-width="2"/><circle class="dot" r="${u?11:8}" fill="${u?'#fff':'#F17012'}"/><text x="${l[0]}" y="${l[1]}" text-anchor="${l[2]}">${NM[k]}</text></g>`});
  svg+=`<g id="mapPlane" opacity="0"><circle r="18" fill="rgba(255,255,255,.15)"/><path d="M14 0 L-8 -9 L-4 0 L-8 9 Z" fill="#fff"/></g>`;
  ss.innerHTML=svg;
  const routes={};$$('.map-route',ss).forEach(r=>{const L=r.getTotalLength();r.dataset.len=L;r.style.strokeDasharray=L;r.style.strokeDashoffset=L;routes[r.dataset.k]=r});
  const city=k=>$(`.map-city[data-k="${k}"]`,ss),card=k=>$(`.sm-card[data-k="${k}"]`,stage),chip=k=>$(`.sm-chip[data-k="${k}"]`,stage);
  const mp=$('#mapPlane'),yr=$('#mapYear'),cap=$('#mapCap'),playBtn=$('#smPlay');
  const still=matchMedia('(prefers-reduced-motion: reduce)').matches||window.LITE;
  const FLY=2300,HOLD=3800,END=4200;

  function place(k){ /* put the card beside its city, in stage pixels */
    const c=card(k);if(!c)return;
    if(innerWidth<=760||k==='END'){c.style.left='';c.style.top='';c.classList.add('docked');return}
    c.classList.remove('docked');
    const g=city(k),m=ss.getScreenCTM();if(!g||!m)return;const p=prj(...C[k]);
    const sr=stage.getBoundingClientRect(),x=p[0]*m.a+m.e-sr.left,y=p[1]*m.d+m.f-sr.top;
    const w=c.offsetWidth||420,h=c.offsetHeight||460,right=x<sr.width*0.55;
    let left=right?x+54:x-54-w;left=Math.max(20,Math.min(sr.width-w-20,left));
    let top=y-h*0.45;top=Math.max(20,Math.min(sr.height-h-90,top));
    c.style.left=left+'px';c.style.top=top+'px';c.style.transformOrigin=`${x-left}px ${y-top}px`;
  }
  function showCard(k){$$('.sm-card',stage).forEach(c=>{const on=c.dataset.k===k;if(on)place(k);c.classList.toggle('on',on);c.setAttribute('aria-hidden',!on)});
    const c=card(k);if(c){yr.textContent=c.dataset.year;cap.textContent=c.dataset.cap;window.paint&&window.paint(c)}
    $$('.sm-chip',stage).forEach(b=>{b.classList.toggle('on',b.dataset.k===k);b.setAttribute('aria-pressed',b.dataset.k===k)})}
  function lit(k,on){const g=city(k);g&&g.classList.toggle('lit',on)}
  function land(k){const g=city(k);if(!g)return;g.classList.remove('pop');void g.getBBox();g.classList.add('pop','lit');const ch=chip(k);ch&&ch.classList.add('done')}
  function reset(){Object.values(routes).forEach(r=>r.style.strokeDashoffset=r.dataset.len);SEQ.forEach(k=>{lit(k,false);const ch=chip(k);ch&&ch.classList.remove('done')});mp.setAttribute('opacity','0')}
  /* jump straight to a city: everything before it drawn */
  function jump(i){reset();for(let j=0;j<=i&&j<SEQ.length;j++){const k=SEQ[j];if(routes[k])routes[k].style.strokeDashoffset=0;lit(k,true);const ch=chip(k);ch&&ch.classList.add('done')}}

  if(still){
    jump(SEQ.length-1);showCard('UYO');stage.classList.add('still');
    $$('.sm-chip',stage).forEach(b=>b.addEventListener('click',()=>showCard(b.dataset.k)));playBtn.hidden=true;
  }else{
    /* timeline: phases in order; each phase {type, k, dur} */
    const PH=[{t:'hold',k:'UYO',d:HOLD}];SEQ.slice(1).forEach(k=>{PH.push({t:'fly',k,d:FLY},{t:'hold',k,d:HOLD})});PH.push({t:'end',k:'END',d:END});
    let i=0,el=0,last=null,playing=true,visible=false,raf=null;
    function enter(n){const ph=PH[n];el=0;
      if(ph.t==='hold'){mp.setAttribute('opacity',ph.k==='UYO'?'0':'1');land(ph.k);showCard(ph.k)}
      else if(ph.t==='fly'){showCard(null);mp.setAttribute('opacity','1')}
      else{showCard('END');mp.setAttribute('opacity','0')}}
    function tick(n){
      if(last!=null&&playing&&visible&&!document.hidden){el+=Math.max(0,Math.min(100,n-last));const ph=PH[i];
        if(ph.t==='fly'){const r=routes[ph.k],L=+r.dataset.len,p=Math.min(1,el/ph.d),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
          r.style.strokeDashoffset=L*(1-e);const q=r.getPointAtLength(L*e),q2=r.getPointAtLength(Math.min(L,L*e+2));
          const a=Math.atan2(q2.y-q.y,q2.x-q.x)*180/Math.PI;mp.setAttribute('transform',`translate(${q.x} ${q.y}) rotate(${a})`)}
        if(el>=ph.d){i=(i+1)%PH.length;if(i===0)reset();enter(i)}}
      last=n;raf=requestAnimationFrame(tick)}
    enter(0);raf=requestAnimationFrame(tick);
    new IntersectionObserver(es=>es.forEach(e=>{visible=e.isIntersecting}),{threshold:.35}).observe(stage);
    function setPlay(on){playing=on;playBtn.setAttribute('aria-pressed',!on);playBtn.setAttribute('aria-label',on?'Pause the tour':'Play the tour');stage.classList.toggle('paused',!on)}
    playBtn.addEventListener('click',()=>setPlay(!playing));
    $$('.sm-chip',stage).forEach(b=>b.addEventListener('click',()=>{const n=SEQ.indexOf(b.dataset.k);jump(n);
      i=PH.findIndex(p=>p.t==='hold'&&p.k===b.dataset.k);const g=city(b.dataset.k);const p=prj(...C[b.dataset.k]);mp.setAttribute('transform',`translate(${p[0]} ${p[1]})`);enter(i);setPlay(false)}));
    stage.addEventListener('keydown',e=>{if(e.key===' '&&e.target===stage){e.preventDefault();setPlay(!playing)}});
  }
  addEventListener('resize',()=>{const on=$('.sm-card.on',stage);on&&place(on.dataset.k)});
}

/* film */
const host=$('#filmHost'),box=$('#filmBox');
if(host&&window.IbomFilm){
  window.IBOM_ASSETS={clouds:optImg('clouds',1920),fleet:optImg('fleet',1920),onboard:optImg('onboard',1920),sunset:optImg('sunset',1920),jet:optImg('jet',1080),logo:'/assets/img/logo.png',logoLight:'/assets/img/logo-light.png'};
  const film=IbomFilm.mount(host);
  const fit=()=>host.style.transform=`scale(${box.clientWidth/1920})`;fit();addEventListener('resize',fit);
  let playing=!reduce&&!window.LITE,ft=0,last=null,visible=false;
  new IntersectionObserver(es=>visible=es[0].isIntersecting,{threshold:.2}).observe(box);
  const icon=$('#filmIcon'),PAUSE=icon.innerHTML,PLAY='<path d="M4 2l12 7-12 7z" fill="#005337"/>';
  const ui=()=>{icon.innerHTML=playing?PAUSE:PLAY;$('#filmPlay').setAttribute('aria-label',playing?'Pause':'Play')};ui();
  $('#filmPlay').onclick=()=>{playing=!playing;ui()};
  $('#filmBar').onclick=e=>{const r=e.currentTarget.getBoundingClientRect();ft=(e.clientX-r.left)/r.width*film.DUR;film.render(ft)};
  film.render(reduce?25:0);
  (function loop(n){if(last!=null&&playing&&visible){ft=(ft+Math.max(0,n-last)/1000)%film.DUR;film.render(ft)}last=n;$('#filmProg').style.width=(ft/film.DUR*100)+'%';requestAnimationFrame(loop)})(performance.now());
}
})();
