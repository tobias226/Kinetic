from html import escape
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2]
iframe=escape((root/'assets/infrastructure_iris.html').read_text(),quote=True)
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;padding:clamp(24px,4vw,55px);background:radial-gradient(ellipse 70% 50% at 70% 14%,#173453 0%,#071321 70%);color:#f0f7ff;font-family:Inter,system-ui,sans-serif}
main{max-width:1320px;margin:auto}.wordmark{font-size:clamp(44px,7.5vw,100px);font-weight:850;letter-spacing:.09em;line-height:1.05}.wordmark span{color:#bed8f7}
.subtitle{font-size:clamp(9px,.95vw,12px);font-weight:750;letter-spacing:.24em;color:#cadef5;margin-top:12px}.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:4vw;align-items:center;margin-top:48px}
.eyebrow{font-size:12px;letter-spacing:.17em;color:#a9c8e5;font-weight:750}.headline{font-size:clamp(39px,4.6vw,67px);font-weight:790;line-height:1.1;letter-spacing:-.055em;margin:17px 0 22px}.headline em{font-style:normal;color:#bed8f7}.desc{font-size:17px;line-height:1.8;color:#c8d9ed;max-width:550px}
.frame{width:100%;height:455px;border:0;display:block;border-radius:18px}.bottom{text-align:center;padding-top:30px}.cta-label{font-size:11px;letter-spacing:.19em;font-weight:750;color:#b0d0f0}.cta{display:inline-block;background:linear-gradient(108deg,#a6d6ff,#c8e9ff);color:#08213b;padding:17px 66px;border-radius:13px;font-weight:780;font-size:18px;box-shadow:0 15px 45px #0006;margin-top:14px}.creator{display:flex;justify-content:space-between;gap:22px;color:#9fbad8;font-size:11px;letter-spacing:.09em;margin-top:34px}
@media(max-width:720px){.grid{grid-template-columns:1fr;gap:20px;margin-top:28px}.frame{height:425px}.headline{font-size:clamp(37px,9vw,54px)}.desc{font-size:15px;margin-bottom:2px}.bottom{padding-top:14px}.cta{width:100%;font-size:16px}.creator{margin-top:20px}.wordmark{font-size:clamp(44px,13vw,70px)}.subtitle{letter-spacing:.11em;line-height:1.8}}
</style></head><body><main>
<div class="wordmark">KINETIC<span>.</span></div>
<div class="subtitle">HUMAN-CENTRIC · TECHNOLOGY-ASSISTED · REAL ASSETS INTELLIGENCE</div>
<div class="grid"><section><div class="eyebrow">SYSTEMS THINKING. HUMAN CONNECTION.</div><h1 class="headline">Connecting Ideas.<br>Connecting People.<br><em>Creating Value.</em></h1>
<p class="desc">A clearer view of UK real assets — bringing opportunities, people and capital together. Technology supports the analysis; human judgement leads the decisions.</p></section>
<iframe title="Illustrative infrastructure iris" srcdoc="__SRCDOC__"></iframe></div>
<div class="bottom"><div class="cta-label">DISCOVER THE THREE PERSPECTIVES</div><span class="cta">Explore KINETIC&nbsp; →</span></div>
<div class="creator"><span>ORIGINAL DESIGN STUDY · NOT A LIVE STREAMLIT SCREENSHOT</span><span>CREATED BY TOBIAS LEUNG</span></div>
</main></body></html>'''.replace('__SRCDOC__',iframe).replace('title="Illustrative infrastructure iris" srcdoc=', 'class="frame" title="Illustrative infrastructure iris" srcdoc=')
Path(__file__).with_name('kinetic-v9-landing-mock.html').write_text(html)
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',390,950)]:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
  problems=[]
  page.on('pageerror',lambda e:problems.append(str(e)))
  page.set_content(html)
  page.wait_for_timeout(1800)
  if name=='mobile':page.screenshot(path=str(Path(__file__).with_name('kinetic-v9-landing-mock-mobile.png')),full_page=True)
  else:page.screenshot(path=str(Path(__file__).with_name('kinetic-v9-landing-mock-desktop.png')),full_page=True)
  print(name, problems)
  page.close()
 b.close()
