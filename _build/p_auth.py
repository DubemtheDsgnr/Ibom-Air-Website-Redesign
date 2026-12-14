from tpl import *

SECNOTE = f'<p class="auth-sec">{ic("shield")}<span>Sample sign-in. These fields hold demo details and won\'t accept a real password.</span></p>'

EYE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7S1 12 1 12z" fill="none" stroke="currentColor" stroke-width="2"/>'
       '<circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="2"/></svg>')

def eye_btn(target):
    return f'<button type="button" class="pw-eye" data-eye="{target}" aria-label="Show password" aria-pressed="false">{EYE}</button>'

def aside(title, lead, items, img):
    lis = ''.join(f'<li>{ic("check")}<span>{t}</span></li>' for t in items)
    return f'''<aside class="auth-side">{ph(img,'auth-bg')}
  <div class="auth-side-in">
    <img class="auth-logo" src="/assets/img/logo-light.png" alt="Ibom Air">
    <div class="as-copy"><h2 class="h2">{title}</h2><p>{lead}</p>
      <ul class="auth-list">{lis}</ul></div>
    <div class="member-card as-card"><img src="/assets/img/logo-light.png" alt=""><div class="num">QI 0042 7719</div><div class="row"><div>Member<b>Ada Okon</b></div><div style="text-align:right">Tier<b>Green Flyer</b></div></div></div>
  </div></aside>'''

EYEJS = '''<script>document.addEventListener('click',e=>{const b=e.target.closest('.pw-eye');if(!b)return;const i=document.getElementById(b.dataset.eye);if(!i)return;const show=i.type==='password';i.type=show?'text':'password';b.setAttribute('aria-pressed',show);b.setAttribute('aria-label',show?'Hide password':'Show password');b.classList.toggle('on',show)});</script>'''

def build():
    body = f'''<section class="auth">
{aside('Welcome <em>back.</em>','Log in to manage trips, check in faster and see your gold stars.',['Your bookings in one place','Faster check-in with saved details','Gold stars, tiers and rewards'],'fleet')}
<div class="auth-main"><div class="auth-card">
  <span class="kicker"><i></i>Ibom Flyer</span>
  <h1 class="display" style="font-size:clamp(32px,3.4vw,44px);margin:12px 0 8px">Log <em>in</em></h1>
  <p class="note" style="margin:0 0 22px">New here? <a href="/account/create" class="ulink">Create an account</a></p>
  {SECNOTE}
  <form id="loginForm" class="auth-form">
    <div class="fld box"><label for="li-id">Email or Ibom Flyer number</label><input id="li-id" value="ada.okon@example.com" readonly></div>
    <div class="fld box pw"><label for="li-pw">Password</label><input id="li-pw" type="password" value="samplepassword" readonly autocomplete="off">{eye_btn('li-pw')}</div>
    <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap"><label class="chk"><input type="checkbox" checked disabled> Keep me logged in</label><button type="button" class="textlink demo-link" data-msg="Password reset isn't available here." style="color:var(--green);font-weight:600">Forgot password?</button></div>
    <button class="btn btn-primary btn-block" type="submit">Log in <span class="arr">→</span></button>
    <div class="or"><span>or</span></div>
    <button type="button" class="btn btn-line btn-block demo-link" data-msg="One-time-code log-in isn't available here.">{ic('phone')} Log in with a one-time code</button>
  </form>
  <p class="note" style="text-align:center;margin-top:22px">Opens the <a class="ulink" href="/ibom-flyer/account">member account</a>.</p>
</div></div></section>
{EYEJS}
<script>document.addEventListener('DOMContentLoaded',()=>document.getElementById('loginForm').addEventListener('submit',e=>{{e.preventDefault();location.href='/ibom-flyer/account'}}))</script>'''
    page('/account/login.html', 'Log in', body, cur='flyer', bodycls='auth-page')

    body = f'''<section class="auth">
{aside('Fly more. <em>Be known.</em>','Create your Ibom Flyer account and start earning gold stars from your first flight.',['Earn gold stars every time you fly','Spend them on tickets, upgrades and date changes','Climb to Orange and Top for priority perks'],'onboard')}
<div class="auth-main"><div class="auth-card">
  <div id="caMain">
  <span class="kicker"><i></i>Join Ibom Flyer</span>
  <h1 class="display" style="font-size:clamp(32px,3.4vw,44px);margin:12px 0 8px">Create an <em>account</em></h1>
  <p class="note" style="margin:0 0 22px">Already a member? <a href="/account/login" class="ulink">Log in</a> · Takes about a minute.</p>
  {SECNOTE}
  <form id="caForm" class="auth-form">
    <fieldset class="ca-group"><legend>About you</legend>
      <div class="form-grid"><div class="fld box"><label for="ca-t">Title</label><input id="ca-t" value="Ms" readonly></div><div class="fld box"><label for="ca-n">Nationality</label><input id="ca-n" value="Nigerian" readonly></div>
      <div class="fld box"><label for="ca-f">First name</label><input id="ca-f" value="Ada" readonly></div><div class="fld box"><label for="ca-l">Last name</label><input id="ca-l" value="Okon" readonly></div></div>
      <p class="note" style="margin-top:2px">Use your name exactly as it appears on your ID or passport.</p>
    </fieldset>
    <fieldset class="ca-group"><legend>How we reach you</legend>
      <div class="form-grid"><div class="fld box"><label for="ca-e">Email address</label><input id="ca-e" value="ada.okon@example.com" readonly></div><div class="fld box"><label for="ca-m">Mobile number</label><input id="ca-m" value="+234 800 000 0000" readonly></div></div>
    </fieldset>
    <fieldset class="ca-group"><legend>Password</legend>
      <div class="fld box pw"><label for="ca-p">Create a password</label><input id="ca-p" type="password" value="samplepassword" readonly autocomplete="off">{eye_btn('ca-p')}</div>
      <div class="pw-meter"><i></i><i></i><i></i><i></i><span>Strong</span></div>
    </fieldset>
    <label class="chk"><input type="checkbox" checked disabled> Send me fares, routes and Ibom Flyer offers</label>
    <label class="chk"><input type="checkbox" checked disabled> I accept the <a class="ulink" href="/ibom-flyer/terms">Ibom Flyer terms &amp; conditions</a></label>
    <button class="btn btn-primary btn-block" type="submit">Create account <span class="arr">→</span></button>
  </form>
  </div>
  <div id="caDone" class="done-step" hidden style="text-align:center;padding:10px 0">
    <div class="done-badge">{ic('check')}</div><h2 class="h3" style="margin:16px 0 6px">Welcome aboard, Ada</h2><p class="note" style="margin:0 0 8px">Your membership number is <b style="color:var(--deep)">QI 0042 7719</b>. You're a Green Flyer.</p>
    <a class="btn btn-primary" href="/ibom-flyer/account" style="margin-top:10px">Go to my account <span class="arr">→</span></a>
  </div>
</div></div></section>
{EYEJS}
<script>document.addEventListener('DOMContentLoaded',()=>document.getElementById('caForm').addEventListener('submit',e=>{{e.preventDefault();document.getElementById('caMain').hidden=true;const d=document.getElementById('caDone');d.hidden=false;scrollTo({{top:0}})}}))</script>'''
    page('/account/create.html', 'Create an account', body, cur='flyer', bodycls='auth-page')
