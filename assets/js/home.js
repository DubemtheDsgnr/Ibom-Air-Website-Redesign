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

/* story map: animated network tour. Map fits the left of the stage; the right column holds the year and the city card. */
const ss=$('#storySvg'),stage=$('#storyStage');
if(ss&&stage){
  const prj=(lon,lat)=>[110+(lon+0.5)*95,70+(9.6-lat)*112];
  const C={UYO:[7.93,5.03],LOS:[3.4,6.45],ABV:[7.4,9.07],PHC:[7.0,4.8],ENU:[7.5,6.45],CBQ:[8.32,4.95],ACC:[-0.19,5.6]};
  const NM={UYO:'Uyo',LOS:'Lagos',ABV:'Abuja',CBQ:'Calabar',ENU:'Enugu',PHC:'Port Harcourt',ACC:'Accra'};
  const LBL={UYO:[0,40,'middle'],LOS:[0,-22,'middle'],ABV:[0,-22,'middle'],CBQ:[16,6,'start'],ENU:[-18,6,'end'],PHC:[-16,6,'end'],ACC:[0,-22,'middle']};
  const SEQ=['UYO','LOS','ABV','PHC','ENU','CBQ','ACC'];
  const BB={x0:80,x1:1040,y0:90,y1:660};
  const U=prj(...C.UYO);
  let svg=`<defs><pattern id="sd" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="rgba(255,255,255,.1)"/></pattern>
    <radialGradient id="sg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#F17012" stop-opacity=".5"/><stop offset="1" stop-color="#F17012" stop-opacity="0"/></radialGradient></defs>
  <rect x="-3000" y="-3000" width="8000" height="8000" fill="url(#sd)"/>
  <path d="M-3000 645 L-160 640 C60 650 260 575 527 568 C680 575 760 650 870 664 C930 672 1000 640 1300 650 L5000 650" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="2"/>
  <text x="430" y="640" class="sea">Gulf of Guinea</text>
`;
  SEQ.slice(1).forEach(k=>{const p=prj(...C[k]);const mx=(U[0]+p[0])/2,my=(U[1]+p[1])/2,dd=Math.hypot(p[0]-U[0],p[1]-U[1]);const f=k==='ACC'?0.32:(dd<160?0.5:0.25);
    svg+=`<path class="map-route" data-k="${k}" d="M${U[0]},${U[1]} Q${mx},${my-dd*f} ${p[0]},${p[1]}"/>`});
  SEQ.forEach(k=>{const p=prj(...C[k]),l=LBL[k],u=k==='UYO';svg+=`<g class="map-city${u?' home':''}" data-k="${k}" transform="translate(${p[0]} ${p[1]})"><g class="cz"><circle class="glow" r="40" fill="url(#sg)"/><circle class="halo" r="${u?20:14}" fill="none" stroke="${u?'#fff':'#F17012'}" stroke-width="2"/><circle class="dot" r="${u?9:7}" fill="${u?'#fff':'#F17012'}"/><text x="${l[0]}" y="${l[1]}" text-anchor="${l[2]}">${NM[k]}</text></g></g>`});
  svg+=`<g id="mapPlane" opacity="0"><circle r="16" fill="rgba(255,255,255,.15)"/><path d="M13 0 L-7 -8 L-3.5 0 L-7 8 Z" fill="#fff"/></g>`;
  ss.innerHTML=svg;
  const routes={};$$('.map-route',ss).forEach(r=>{const L=r.getTotalLength();r.dataset.len=L;r.style.strokeDasharray=L;r.style.strokeDashoffset=L;routes[r.dataset.k]=r});
  const city=k=>$(`.map-city[data-k="${k}"]`,ss),card=k=>$(`.sm-card[data-k="${k}"]`,stage),chip=k=>$(`.sm-chip[data-k="${k}"]`,stage);
  const mp=$('#mapPlane'),yr=$('#mapYear'),cap=$('#mapCap'),playBtn=$('#smPlay'),panel=$('.sm-panel',stage);
  const still=matchMedia('(prefers-reduced-motion: reduce)').matches||window.LITE;
  const FLY=2300,HOLD=4200,END=4200;
  let vb=[0,0,1,1],sc=1,cur=null;
  const mob=()=>innerWidth<=860;
  /* fit the cities into the free area beside the panel */
  function fit(){
    const r=stage.getBoundingClientRect(),W=r.width,H=ss.clientHeight;if(!W||!H)return;
    let L,R,T,B;
    if(mob()){L=14;R=20;T=90;B=10}
    else{const pr=panel.getBoundingClientRect();L=Math.max(28,(W-1240)/2);R=W-(pr.left-r.left)+56;T=56;B=96}
    const bw=BB.x1-BB.x0,bh=BB.y1-BB.y0,aw=Math.max(100,W-L-R),ah=Math.max(100,H-T-B);
    sc=Math.min(aw/bw,ah/bh,1.7);const ox=L+(aw-bw*sc)/2,oy=T+(ah-bh*sc)/2;
    vb=[BB.x0-ox/sc,BB.y0-oy/sc,W/sc,H/sc];ss.setAttribute('viewBox',vb.map(v=>v.toFixed(1)).join(' '));
    const k=mob()?Math.max(1,0.6/sc):Math.max(1,0.8/sc);$$('.cz',ss).forEach(g=>g.setAttribute('transform',`scale(${k.toFixed(2)})`));mp.setAttribute('data-k',k);
  }
  function showCard(k){
    if(k===cur)return;cur=k;
    $$('.sm-card',stage).forEach(c=>{const on=c.dataset.k===k;c.classList.toggle('on',on);c.setAttribute('aria-hidden',!on)});
    const c=card(k);if(c){yr.textContent=c.dataset.year;cap.textContent=c.dataset.cap;window.paint&&window.paint(c)}
    $$('.sm-chip',stage).forEach(b=>{b.classList.toggle('on',b.dataset.k===k);b.setAttribute('aria-pressed',b.dataset.k===k)});
    const ch=chip(k);if(ch&&ch.parentElement.scrollWidth>ch.parentElement.clientWidth)ch.parentElement.scrollTo({left:ch.offsetLeft-40,behavior:'smooth'});
  }
  function lit(k,on){const g=city(k);g&&g.classList.toggle('lit',on)}
  function land(k){const g=city(k);if(!g)return;g.classList.remove('pop');void g.getBBox();g.classList.add('pop','lit');const ch=chip(k);ch&&ch.classList.add('done')}
  function reset(){Object.values(routes).forEach(r=>r.style.strokeDashoffset=r.dataset.len);SEQ.forEach(k=>{lit(k,false);city(k).classList.remove('pop');const ch=chip(k);ch&&ch.classList.remove('done')});mp.setAttribute('opacity','0')}
  function jump(i){reset();for(let j=0;j<=i&&j<SEQ.length;j++){const k=SEQ[j];if(routes[k])routes[k].style.strokeDashoffset=0;lit(k,true);const ch=chip(k);ch&&ch.classList.add('done')}}
  fit();
  if(still){
    jump(SEQ.length-1);showCard('UYO');stage.classList.add('still');
    $$('.sm-chip',stage).forEach(b=>b.addEventListener('click',()=>showCard(b.dataset.k)));playBtn.hidden=true;
  }else{
    const PH=[{t:'hold',k:'UYO',d:HOLD}];SEQ.slice(1).forEach(k=>{PH.push({t:'fly',k,d:FLY},{t:'hold',k,d:HOLD})});PH.push({t:'end',k:'END',d:END});
    let i=0,el=0,last=null,playing=true,visible=false;
    function enter(n){const ph=PH[n];el=0;
      if(ph.t==='hold'){mp.setAttribute('opacity',ph.k==='UYO'?'0':'1');land(ph.k);showCard(ph.k)}
      else if(ph.t==='fly'){mp.setAttribute('opacity','1');const c=card(cur);c&&c.classList.add('dim')}
      else{showCard('END');mp.setAttribute('opacity','0')}
      if(ph.t!=='fly')$$('.sm-card.dim',stage).forEach(c=>c.classList.remove('dim'))}
    function tick(n){
      if(last!=null&&playing&&visible&&!document.hidden){el+=Math.max(0,Math.min(100,n-last));const ph=PH[i];
        if(ph.t==='fly'){const r=routes[ph.k],L=+r.dataset.len,p=Math.min(1,el/ph.d),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
          r.style.strokeDashoffset=L*(1-e);const q=r.getPointAtLength(L*e),q2=r.getPointAtLength(Math.min(L,L*e+2));
          const a=Math.atan2(q2.y-q.y,q2.x-q.x)*180/Math.PI;mp.setAttribute('transform',`translate(${q.x} ${q.y}) rotate(${a})`)}
        if(el>=ph.d){i=(i+1)%PH.length;if(i===0){reset();cur=null}enter(i)}}
      last=n;requestAnimationFrame(tick)}
    enter(0);requestAnimationFrame(tick);
    new IntersectionObserver(es=>es.forEach(e=>{visible=e.isIntersecting}),{threshold:.35}).observe(stage);
    function setPlay(on){playing=on;playBtn.setAttribute('aria-pressed',!on);playBtn.setAttribute('aria-label',on?'Pause the tour':'Play the tour');stage.classList.toggle('paused',!on)}
    playBtn.addEventListener('click',()=>setPlay(!playing));
    $$('.sm-chip',stage).forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.k;jump(SEQ.indexOf(k));
      i=PH.findIndex(p=>p.t==='hold'&&p.k===k);const p=prj(...C[k]);mp.setAttribute('transform',`translate(${p[0]} ${p[1]})`);enter(i);setPlay(false)}));
  }
  let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(fit,120)});
  document.fonts&&document.fonts.ready.then(fit);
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
