from tpl import *

NOTE = f'<div class="callout warn" style="margin-bottom:22px">{ic("info")}<span><b>Concept screen.</b> Fields hold sample values and can\'t be edited. This site never collects log-in details — never enter your real Ibom Air password on a concept site.</span></div>'

def aside(title, lead, items, img):
    lis = ''.join(f'<li>{ic("check")}<span>{t}</span></li>' for t in items)
    return f'''<aside class="auth-side">{cine_bg(img)}<div class="auth-side-in">
  <img src="/assets/img/logo-light.png" alt="Ibom Air" style="height:34px;width:auto">
  <div><h2 class="h2" style="color:#fff">{title}</h2><p style="opacity:.85;margin:14px 0 22px;max-width:380px">{lead}</p><ul class="auth-list">{lis}</ul></div>
  <div class="member-card" style="transform:rotate(-3deg);max-width:300px;justify-self:start"><img src="/assets/img/logo-light.png" alt=""><div class="num" style="font-size:15px">QI 0042 7719</div><div class="row"><div>Member<b>Ada Okon</b></div><div style="text-align:right">Tier<b>Green</b></div></div></div>
</div></aside>'''

def build():
    body = f'''<section class="auth">
{aside('Welcome <em>back.</em>','Log in to manage trips, check in faster and see your gold stars.',['Your bookings in one place','Faster check-in with saved details','Gold stars, tiers and rewards'],'sunset')}
<div class="auth-main"><div class="auth-card">
  <span class="kicker"><i></i>Ibom Flyer</span>
  <h1 class="display" style="font-size:clamp(32px,3.4vw,44px);margin:12px 0 8px">Log <em>in</em></h1>
  <p class="note" style="margin:0 0 22px">New here? <a href="/account/create" class="ulink">Create an account</a></p>
  {NOTE}
  <form id="loginForm" class="auth-form">
    <div class="fld box"><label for="li-id">Email or Ibom Flyer number</label><input id="li-id" value="ada.okon@example.com" readonly></div>
    <div class="fld box pw"><label for="li-pw">Password</label><input id="li-pw" type="password" value="samplepassword" readonly autocomplete="off"><button type="button" class="textlink demo-link" data-msg="Show/hide password is part of the design.">Show</button></div>
    <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap"><label class="chk"><input type="checkbox" checked disabled> Keep me logged in</label><button type="button" class="textlink demo-link" data-msg="Password reset is part of the concept." style="color:var(--green);font-weight:600">Forgot password?</button></div>
    <button class="btn btn-primary btn-block" type="submit">Log in <span class="arr">→</span></button>
    <div class="or"><span>or</span></div>
    <button type="button" class="btn btn-line btn-block demo-link" data-msg="One-time-code log-in is part of the concept.">{ic('phone')} Log in with a one-time code</button>
  </form>
  <p class="note" style="text-align:center;margin-top:22px">Opens a <a class="ulink" href="/ibom-flyer/account">sample member account</a>.</p>
</div></div></section>
<script>document.addEventListener('DOMContentLoaded',()=>document.getElementById('loginForm').addEventListener('submit',e=>{{e.preventDefault();location.href='/ibom-flyer/account'}}))</script>'''
    page('/account/login.html', 'Log in', body, cur='flyer', bodycls='auth-page')

    steps = ['Your details','Contact','Security']
    body = f'''<section class="auth">
{aside('Fly more. <em>Be known.</em>','Create your Ibom Flyer account and start earning gold stars from your first flight.',['Earn gold stars every time you fly','Spend them on tickets, upgrades and date changes','Climb to Orange and Top for priority perks'],'flyer')}
<div class="auth-main"><div class="auth-card">
  <span class="kicker"><i></i>Join Ibom Flyer</span>
  <h1 class="display" style="font-size:clamp(32px,3.4vw,44px);margin:12px 0 8px">Create an <em>account</em></h1>
  <p class="note" style="margin:0 0 22px">Already a member? <a href="/account/login" class="ulink">Log in</a></p>
  {NOTE}
  <ol class="steps mini" id="caSteps">{''.join(f'<li class="{"on" if i==0 else ""}">{s}</li>' for i,s in enumerate(steps))}</ol>
  <form id="caForm" class="auth-form" style="margin-top:20px">
    <div class="ca-step" data-s="0">
      <div class="form-grid"><div class="fld box"><label>Title</label><input value="Ms" readonly></div><div class="fld box"><label>Nationality</label><input value="Nigerian" readonly></div>
      <div class="fld box"><label>First name</label><input value="Ada" readonly></div><div class="fld box"><label>Last name</label><input value="Okon" readonly></div>
      <div class="fld box full"><label>Date of birth</label><input value="14 / 03 / 1996" readonly></div></div>
      <p class="note">Use your name exactly as it appears on your passport. You must be 16 or over and have flown Ibom Air.</p>
    </div>
    <div class="ca-step" data-s="1" hidden>
      <div class="fld box"><label>Email address</label><input value="ada.okon@example.com" readonly></div>
      <div class="fld box"><label>Mobile number</label><input value="+234 800 000 0000" readonly></div>
      <label class="chk"><input type="checkbox" checked disabled> Send me fares, routes and Ibom Flyer offers</label>
    </div>
    <div class="ca-step" data-s="2" hidden>
      <div class="fld box"><label>Create a password</label><input type="password" value="samplepassword" readonly autocomplete="off"></div>
      <div class="pw-meter"><i></i><i></i><i></i><i></i><span>Strong</span></div>
      <ul class="pw-rules"><li>{ic('check')}At least 8 characters</li><li>{ic('check')}A number</li><li>{ic('check')}An upper- and lower-case letter</li></ul>
      <label class="chk"><input type="checkbox" checked disabled> I accept the <a class="ulink" href="/ibom-flyer/terms">Ibom Flyer terms &amp; conditions</a></label>
    </div>
    <div class="ca-step done-step" data-s="3" hidden style="text-align:center;padding:10px 0">
      <div class="done-badge">{ic('check')}</div><h2 class="h3" style="margin:16px 0 6px">Welcome aboard, Ada</h2><p class="note" style="margin:0 0 8px">Your membership number is <b style="color:var(--deep)">QI 0042 7719</b>. You're a Green Flyer.</p>
      <a class="btn btn-primary" href="/ibom-flyer/account" style="margin-top:10px">Go to my account <span class="arr">→</span></a>
    </div>
    <div class="ca-nav"><button type="button" class="btn btn-line" id="caBack" hidden>← Back</button><button type="submit" class="btn btn-primary" id="caNext" style="margin-left:auto">Continue <span class="arr">→</span></button></div>
  </form>
</div></div></section>
<script>document.addEventListener('DOMContentLoaded',()=>{{let s=0;const st=[...document.querySelectorAll('.ca-step')],li=[...document.querySelectorAll('#caSteps li')],nx=document.getElementById('caNext'),bk=document.getElementById('caBack');
function go(n){{s=n;st.forEach(x=>x.hidden=+x.dataset.s!==s);li.forEach((x,i)=>{{x.className=i<s?'done':i===s?'on':''}});bk.hidden=s===0||s===3;nx.hidden=s===3;nx.innerHTML=(s===2?'Create account':'Continue')+' <span class="arr">→</span>'}}
document.getElementById('caForm').addEventListener('submit',e=>{{e.preventDefault();go(Math.min(3,s+1))}});bk.onclick=()=>go(Math.max(0,s-1))}})</script>'''
    page('/account/create.html', 'Create an account', body, cur='flyer', bodycls='auth-page')
