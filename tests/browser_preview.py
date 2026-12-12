from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True, executable_path='/usr/bin/chromium', args=['--no-sandbox','--disable-dev-shm-usage'])
    for name,w,h in [('desktop',900,595),('mobile',390,580)]:
        page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
        problems=[]
        page.on('pageerror',lambda exc: problems.append(str(exc)))
        page.set_content((ROOT/'assets'/'infrastructure_iris.html').read_text(), wait_until='load')
        page.wait_for_timeout(2500)
        page.screenshot(path=str(ROOT/'docs'/'previews'/f'kinetic-v9-infrastructure-iris-{name}.png'))
        print(name,'title',page.title(),'canvas',page.locator('canvas').count(),'problems',problems)
        page.close()
    browser.close()
