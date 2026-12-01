from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile
p=Path(__file__).resolve().parent
out=Path(tempfile.gettempdir())/'csgt-ui-v2-qa';out.mkdir(exist_ok=True)
errors=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',headless=True,args=['--allow-file-access-from-files'])
 page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto((p/'index.html').as_uri());page.wait_for_timeout(800)
 assert page.locator('.chapter:visible').count()==1
 assert page.locator('.chapter').count()==7
 assert page.locator('.stat').count()==4
 page.screenshot(path=str(out/'desktop.png'))
 print('Desktop width',page.evaluate('document.documentElement.scrollWidth'),flush=True)
 page.locator('.nav-item[data-page="3"]').click();page.wait_for_timeout(400)
 assert page.locator('.chapter[data-page="3"]').is_visible()
 assert not page.locator('#dashboard').is_visible()
 page.locator('a[href="#brakeLab"]').first.click();page.wait_for_timeout(600)
 page.locator('#speed').fill('80')
 assert '100' in page.locator('#distance').inner_text() or page.locator('#distance').inner_text()!='66,4 m'
 page.locator('#brakeLab button').last.click()
 assert page.locator('#distance').inner_text()=='66,4 m'
 page.locator('#brakeLab button').first.click()
 page.wait_for_timeout(500)
 page.locator('#brakeLab').screenshot(path=str(out/'brake.png'))
 page.locator('#query').fill('diem mu');page.wait_for_timeout(300)
 assert page.locator('.search-hit').count()>0
 page.locator('.search-hit').first.click();page.wait_for_timeout(350)
 assert page.locator('.search-highlight').is_visible()
 page.locator('#modeBtn').click();page.wait_for_timeout(300)
 assert page.locator('.chapter:visible').count()==7
 page.locator('figure img').first.click();assert page.locator('#imageDialog').is_visible();page.locator('#closeImage').click()
 page.emulate_media(media='print');assert page.locator('.chapter:visible').count()==7
 page.emulate_media(media='screen')
 mobile=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
 mobile.on('pageerror',lambda e: errors.append(str(e)))
 mobile.goto((p/'index.html').as_uri());mobile.wait_for_timeout(500)
 print('Mobile width',mobile.evaluate('document.documentElement.scrollWidth'),flush=True)
 mobile.screenshot(path=str(out/'mobile.png'))
 mobile.locator('#menuToggle').click();assert mobile.locator('body').evaluate('(e)=>e.classList.contains("nav-open")')
 mobile.locator('.nav-item[data-page="2"]').click();mobile.wait_for_timeout(350)
 assert mobile.locator('.chapter[data-page="2"]').is_visible()
 assert not mobile.locator('body').evaluate('(e)=>e.classList.contains("nav-open")')
 print('Errors',errors,'screenshots',str(out),flush=True)
 browser.close()
 assert not errors,errors
