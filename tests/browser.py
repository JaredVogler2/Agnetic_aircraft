"""Optional headless Chromium checks with Playwright."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil

from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
handler=partial(SimpleHTTPRequestHandler,directory=str(Path(__file__).resolve().parents[1]/"dashboard"))
server=ThreadingHTTPServer(("127.0.0.1",0),handler)
Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium'))
    for width in (390,1366):
        page=b.new_page(viewport={'width':width,'height':844})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_default_timeout(3000)
        page.goto(url)
        page.locator('.hero').wait_for()
        page.screenshot(path=f'/tmp/air-{width}.png')
        for k in page.evaluate('Object.keys(sections)')+page.evaluate("list('LAB').concat(list('R3')).map(x=>x.id)")+['REV-TEC','REV-SEA','REV-ASM','BRF-0787','INV-0021']:
            page.evaluate('k=>{location.hash=k;render()}',k)
            assert page.locator('main').inner_text(),k
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,k)
        page.locator('#trim').fill('0')
        assert 'B 6.0' in page.locator('output').first.inner_text()
        page.locator('button').last.click()
        assert 'Falling load' in page.locator('output').last.inner_text()
        page.locator('a[href="#graph/INV-0021"]').click()
        page.locator('svg a').first.click()
        page.wait_for_function('location.hash.startsWith("#graph/PRB")')
        page.locator('#query').fill('Rebound fork')
        page.locator('#items a[href="#INV-0005"]').click()
        page.locator('h1').filter(has_text='Rebound fork').wait_for()
        page.locator('nav a[href="#compare"]').click()
        page.locator('#c1').select_option('INV-0001')
        assert 'Twin lag' in page.locator('#v1').inner_text()
        page.locator('nav a[href="#lab"]').click()
        page.locator('#f0 input').first.fill('0')
        assert '-10,000' in page.locator('#f0 output').inner_text()
        assert not errors,errors
        print(width,'passed')
        page.goto(url+'Airframe.html#INV-0021')
        page.locator('#trim').wait_for()
        assert page.evaluate('Object.keys(db).length')>=479
        page.locator('nav a[href="#LAB"]').click()
        page.locator('a[href="#LAB-C2"]').first.click()
        assert 'minimum 2' in page.locator('output').first.inner_text()
        page.locator('#datum').select_option(index=1)
        assert 'minimum 4' in page.locator('output').first.inner_text()
        for index, minimum in [(2, '2'), (3, '2.8'), (4, '0.8')]:
            page.locator('#datum').select_option(index=index)
            assert f'minimum {minimum} · Review splice' in page.locator('output').first.inner_text()
        page.locator('nav a[href="#LAB"]').click()
        page.locator('a[href="#LAB-M4"]').first.click()
        page.locator('#feature').select_option(index=2)
        assert 'angle reading' in page.locator('.verdict').inner_text()
        page.locator('#feature').select_option(index=3)
        assert 'Blind spot' in page.locator('.verdict').inner_text()
        page.locator('#span').select_option(index=1)
        assert 'signal' in page.locator('.verdict').inner_text()
        page.screenshot(path=f'/tmp/sector-{width}.png')
        page.locator('a[href="#LAB-M4X"]').first.click()
        page.wait_for_function('location.hash==="#LAB-M4X"')
        assert not errors,errors
        page.locator('nav a[href="#R3"]').click()
        page.locator('a[href="#R3-G3"]').first.click()
        assert 'False pass' in page.locator('#loaded').inner_text()
        page.screenshot(path=f'/tmp/gr3/gauge-{width}.png')
        page.locator('#ratio').fill('0')
        assert 'Hold' in page.locator('#loaded').inner_text()
        page.locator('nav a[href="#R3"]').click()
        page.locator('a[href="#R3-NX3"]').first.click()
        assert 'Mean = 0' in page.locator('output').first.inner_text()
        assert page.locator('#arrays span').count()==32
        for choice,mean in [(1,0),(2,6)]:
            page.locator('#bias').select_option(index=choice)
            assert f'Mean = {mean}' in page.locator('output').first.inner_text()
        page.screenshot(path=f'/tmp/gr3/coupon-{width}.png')
        page.locator('nav a[href="#R3"]').click()
        page.locator('a[href="#R3-IP3"]').first.click()
        page.locator('article a[href="#LAB-C4"]').first.click()
        page.wait_for_function('location.hash==="#LAB-C4"')
        assert not errors,errors
        page.close()
    b.close()
