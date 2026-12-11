window.IbomFilm = (function(){
  const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
  const P=(t,a,b)=>clamp((t-a)/(b-a));
  const eo=x=>1-Math.pow(1-x,3);
  const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
  const eb=x=>{const c1=1.5,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
  const DUR=26;
  const prj=(lon,lat)=>[700+(lon+0.5)*120, 260+(9.6-lat)*130];
  const CITIES=[
    ['Uyo',7.93,5.03,0,78,'middle'],['Lagos',3.4,6.45,0,-30,'middle'],['Abuja',7.4,9.07,0,-30,'middle'],
    ['Enugu',7.5,6.45,-24,8,'end'],['Port Harcourt',7.0,4.8,-10,52,'end'],['Calabar',8.32,4.95,28,10,'start'],['Accra',-0.19,5.6,0,-30,'middle']
  ];
  function mount(host){
    const A=window.IBOM_ASSETS;
    const stage=document.createElement('div'); stage.className='f-stage';
    const pts=CITIES.map(c=>prj(c[1],c[2])); const U=pts[0];
    const routes=pts.slice(1).map(p=>{const mx=(U[0]+p[0])/2,my=(U[1]+p[1])/2,d=Math.hypot(p[0]-U[0],p[1]-U[1]);const f=p[0]<800?0.5:0.32;return `M${U[0]},${U[1]} Q${mx},${my-d*f} ${p[0]},${p[1]}`});
    const bg=u=>`<div class="f-bg" style="background-image:url('${u}')"></div>`;
    stage.innerHTML=`
    <section class="f-s f-s1">${bg(A.clouds)}<div class="f-shade"></div>
      <div class="f-lines"><div class="f-line"><span>Every journey</span></div><div class="f-line"><span>begins with</span></div><div class="f-line"><span>a <em>welcome.</em></span></div></div>
      <div class="f-tag">A STORY IN FIVE SCENES</div></section>
    <section class="f-s f-s2">${bg(A.fleet)}<div class="f-shade"></div>
      <div class="f-h f-black">Born in <span class="f-serif f-o" >Uyo.</span></div>
      <div class="f-sub">Since 2019, carrying Akwa Ibom's warmth across Nigeria and West Africa.</div></section>
    <section class="f-s f-s3"><svg class="f-map" viewBox="0 0 1920 1080">
      <defs><pattern id="fdots" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="2" fill="rgba(255,255,255,.12)"/></pattern></defs>
      <rect width="1920" height="1080" fill="url(#fdots)"/>
      <path d="M560 800 C780 810 1000 700 1168 700 C1340 700 1440 905 1600 925 C1690 935 1720 895 1800 905 L1920 890" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3"/>
      <text x="1130" y="905" font-family="Inter" font-size="34" font-style="italic" font-weight="300" fill="rgba(255,255,255,.55)">Gulf of Guinea</text>
      ${routes.map((d,i)=>`<path class="frt" d="${d}" fill="none" stroke="#F17012" stroke-width="5" stroke-linecap="round"/>`).join('')}
      ${pts.map((p,i)=>`<g class="fct"><circle r="${i?13:20}" fill="${i?'#F17012':'#fff'}"/><circle r="${i?26:40}" fill="none" stroke="${i?'#F17012':'#fff'}" stroke-width="2" opacity=".5"/><text class="f-city" x="${CITIES[i][3]}" y="${CITIES[i][4]}" text-anchor="${CITIES[i][5]}">${CITIES[i][0]}</text></g>`).join('')}
      <circle id="fdot" r="9" fill="#fff"/></svg>
      <div class="f-h f-black">Seven cities.<br><em class="f-serif">One standard.</em></div>
      <div class="f-sub">From our home at Victor Attah International to Lagos, Abuja and across the Gulf to Accra.</div></section>
    <section class="f-s f-s4">${bg(A.onboard)}<div class="f-shade"></div><div class="f-h f-black">Thoughtful from<br>check-in to <span class="f-serif f-o" >touchdown.</span></div>
      <div class="f-cards"><div class="f-card"><div class="f-num" data-n="24">0<small>h</small></div><div class="f-lab">Online check-in opens<br>before you fly</div></div>
      <div class="f-card"><div class="f-num" data-n="20">0<small>kg</small></div><div class="f-lab">Checked baggage<br>in Economy</div></div>
      <div class="f-card"><div class="f-num">IOSA</div><div class="f-lab">Certified operator —<br>safety, audited</div></div></div></section>
    <section class="f-s f-s5">${bg(A.sunset)}<div class="f-shade"></div><img class="f-jet" src="${A.jet}" alt="">
      <div class="f-end"><img class="f-logo" src="${A.logo}" alt="Ibom Air"><div class="f-tagline">A New Experience.</div>
      <svg class="f-ul" width="1920" height="1080"><path id="ful" d="M560 860 C820 900 1100 900 1360 860" fill="none" stroke="#F17012" stroke-width="5" stroke-linecap="round"/></svg>
      <div class="f-note">UNOFFICIAL CONCEPT FILM · NOT AFFILIATED WITH IBOM AIR</div></div></section>
    <img class="f-bug" src="${A.logoLight}" alt="">`;
    host.appendChild(stage);
    const $=s=>stage.querySelector(s), $$=s=>[...stage.querySelectorAll(s)];
    const S=$$('.f-s'), BG=S.map(s=>s.querySelector('.f-bg')), lines=$$('.f-line span');
    const rts=$$('.frt'), lens=rts.map(r=>r.getTotalLength()), cts=$$('.fct'), dot=$('#fdot');
    const nums=$$('.f-num'), cards=$$('.f-card'), ul=$('#ful'), ulL=ul.getTotalLength(), jet=$('.f-jet'), end=$('.f-end'), bug=$('.f-bug');
    const set=(el,o)=>Object.assign(el.style,o);
    const kb=(i,t,a,b,z0,z1,x0,x1,y0=0,y1=0)=>{const p=P(t,a,b);const z=z0+(z1-z0)*p;BG[i].style.transform=`translate(${x0+(x1-x0)*p}px,${y0+(y1-y0)*p}px) scale(${z})`};
    function render(t){
      t=((t%DUR)+DUR)%DUR;
      const win=[[0,5.2],[4,10.8],[9.6,16.8],[15.8,20.8],[19.8,DUR+1]];
      S.forEach((s,i)=>s.style.display=(t>=win[i][0]&&t<=win[i][1])?'':'none');
      // S1 — clouds, slow push
      kb(0,t,0,5.2,1.0,1.12,0,-40,0,20);
      lines.forEach((l,i)=>{const p=eo(P(t,.3+i*.28,1.3+i*.28));set(l,{transform:`translateY(${(1-p)*110}%)`})});
      set($('.f-tag'),{opacity:P(t,1.4,2.2)});
      // S2 — fleet, circle reveal + pan
      S[1].style.clipPath=`circle(${eio(P(t,4,5.1))*2300}px at 1650px 300px)`;
      kb(1,t,4,10.8,1.14,1.02,60,-60);
      const h2=eo(P(t,5,6)); set($('.f-s2 .f-h'),{opacity:h2,transform:`translateY(${(1-h2)*60}px)`});
      const s2=eo(P(t,5.6,6.6)); set($('.f-s2 .f-sub'),{opacity:s2,transform:`translateY(${(1-s2)*40}px)`});
      // S3 — map
      set(S[2],{transform:`translateY(${(1-eio(P(t,9.6,10.6)))*1080}px)`});
      cts.forEach((c,i)=>{const d=i?0.6+i*.42:0;const p=eb(P(t,10.4+d,10.9+d));c.setAttribute('transform',`translate(${pts[i][0]} ${pts[i][1]}) scale(${p})`)});
      let last=-1; rts.forEach((r,i)=>{const p=eio(P(t,11+i*.42,11.8+i*.42));r.style.strokeDasharray=lens[i];r.style.strokeDashoffset=lens[i]*(1-p);if(p>0)last=i});
      if(last>=0){const p=eio(P(t,11+last*.42,11.8+last*.42));const q=rts[last].getPointAtLength(lens[last]*p);dot.setAttribute('cx',q.x);dot.setAttribute('cy',q.y)}else dot.setAttribute('cx',-50);
      const h3=eo(P(t,10.5,11.4)); set($('.f-s3 .f-h'),{opacity:h3,transform:`translateY(${(1-h3)*50}px)`});
      set($('.f-s3 .f-sub'),{opacity:eo(P(t,11.2,12))});
      // S4 — on board
      S[3].style.clipPath=`inset(0 0 0 ${(1-eio(P(t,15.8,16.7)))*100}%)`;
      kb(3,t,15.8,20.8,1.05,1.16,0,0,0,-20);
      const h4=eo(P(t,16.3,17.1)); set($('.f-s4 .f-h'),{opacity:h4,transform:`translateX(${(1-h4)*-60}px)`});
      cards.forEach((c,i)=>{const p=eb(P(t,16.8+i*.25,17.6+i*.25));set(c,{transform:`translateY(${(1-p)*500}px) rotate(${(1-p)*(i-1)*6}deg)`})});
      nums.forEach((n,i)=>{if(n.dataset.n){const v=Math.round(eo(P(t,17+i*.25,18.4+i*.25))*n.dataset.n);n.innerHTML=`${v}<small>${i?'kg':'h'}</small>`}else{const k=Math.ceil(P(t,17.6,18.6)*4);n.textContent='IOSA'.slice(0,k)||' '}});
      // S5 — sunset take-off, then logo
      S[4].style.clipPath=`circle(${eio(P(t,19.8,20.8))*1200}px at 960px 540px)`;
      kb(4,t,19.8,22.6,1.15,1.0,0,0);
      const j=P(t,20,22.4); const je=eio(j);
      set(jet,{transform:`translate(${-1200+je*2600}px,${760-je*720}px) rotate(${-8-je*6}deg) scale(${0.8+je*0.5})`});
      const e=eio(P(t,22,22.7)); end.style.clipPath=`circle(${e*1200}px at 960px 540px)`;
      const w5=eo(P(t,22.3,23.1)); set($('.f-logo'),{opacity:w5,transform:`scale(${0.92+w5*0.08})`});
      const g5=eo(P(t,22.7,23.4)); set($('.f-tagline'),{opacity:g5,transform:`translateY(${(1-g5)*30}px)`});
      const u=eio(P(t,23,23.8)); ul.style.strokeDasharray=ulL; ul.style.strokeDashoffset=ulL*(1-u);
      set($('.f-note'),{opacity:P(t,23.1,23.6)});
      // logo bug on photo scenes
      set(bug,{opacity:P(t,0.6,1.4)*(1-P(t,21.6,22.1))});
    }
    return {render,DUR,stage};
  }
  return {mount,DUR};
})();
