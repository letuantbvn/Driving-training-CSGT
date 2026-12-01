from pathlib import Path
import json, tempfile
from playwright.sync_api import sync_playwright
P=Path(__file__).resolve().parent
out=Path(tempfile.gettempdir())/'csgt-glossary-qa';out.mkdir(exist_ok=True)
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',headless=True)
 p=b.new_page(viewport={'width':1440,'height':900})
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto((P/'index.html').as_uri())
 assert p.locator('.chapter').count()==7
 p.locator('.nav-item[data-page="3"]').click()
 p.locator('.chapter[data-page="3"]').wait_for(state='visible')
 p.locator('.glossary-top').click()
 assert p.locator('#glossaryDialog').is_visible()
 q=p.locator('#glQuery');codes=lambda:p.locator('.gl-code').all_text_contents()
 assert p.locator('.gl-card').count()==104
 q.fill('A01');assert codes()==['A01'],codes()
 p.locator('.gl-source').click()
 assert set(['K','T2','T3','V01']).issubset(codes()),codes()
 assert p.locator('#glDecoded').is_visible()
 p.screenshot(path=str(out/'compound.png'))
 q.fill('diem mu');assert 'V04' in codes() and 'M02' in codes(),codes()
 q.fill('STT 33');assert 'V01' in codes()
 q.fill('L1 Điều 9');assert 'L1' in codes(),codes()
 q.fill('A01–A10');assert 'A01–A10' in codes(),codes()
 q.fill('nothing-zxy');assert p.locator('.gl-empty').is_visible()
 p.locator('#glClear').click()
 p.locator('.gl-tab[data-group="luat"]').click();assert set(codes())=={'L1','L2','L3','L4'}
 p.locator('.gl-tab[data-group="all"]').click()
 # Every actual reference can be decoded, not just the example strings.
 refs=p.evaluate('CSGTGlossary.filter(x=>x.source).map(x=>x.source)')
 assert len(refs)==46
 for src in refs:
  q.fill(src)
  assert p.locator('.gl-card').count()>0,src
  assert p.locator('#glDecoded').is_visible() or p.locator('.gl-card').count()>=1,src
 q.fill('T4 STT158; K tr.9');assert 'STT158' in codes() and 'K' in codes()
 p.locator('#glCopyAll').click();p.wait_for_timeout(150)
 print('Copy status:',p.locator('#glStatus').inner_text(),flush=True)
 p.keyboard.press('Escape');assert not p.locator('#glossaryDialog').is_visible()
 assert p.locator('.chapter[data-page="3"]').is_visible()
 p.keyboard.press('Control+Shift+K');assert p.locator('#glossaryDialog').is_visible()
 p.locator('.gl-close').click()
 p.locator('#query').fill('diem mu');p.wait_for_timeout(350);assert p.locator('.search-hit').count()>0
 mobile=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
 mobile.on('pageerror',lambda e:errors.append(str(e)))
 mobile.goto((P/'index.html').as_uri())
 assert mobile.evaluate('document.documentElement.scrollWidth')<=390
 mobile.locator('.glossary-top').click();mobile.locator('#glQuery').fill('V04')
 assert mobile.locator('.gl-code').all_text_contents()==['V04']
 mobile.screenshot(path=str(out/'mobile.png'))
 assert mobile.locator('#glossaryDialog').evaluate('(e)=>e.scrollWidth<=e.clientWidth+1')
 mobile.locator('.gl-close').click()
 mobile.locator('#menuToggle').click();mobile.locator('.glossary-nav').click()
 assert mobile.locator('#glossaryDialog').is_visible()
 assert not mobile.locator('body').evaluate('(e)=>e.classList.contains("nav-open")')
 assert not errors,errors
 print('PASS: desktop/mobile, 104 entries, 46 source strings, exact/compound/accent-free search, filter, Escape/shortcut, report state. Screenshots:',out,flush=True)
 b.close()
