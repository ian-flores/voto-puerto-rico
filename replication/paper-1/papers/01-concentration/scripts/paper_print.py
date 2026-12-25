import os, shutil
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 p=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('chromium-browser'),args=['--no-sandbox']).new_page(viewport={'width':360,'height':820})
 p.goto('http://127.0.0.1:3000/research/paper.html')
 p.evaluate("""document.querySelectorAll("a").forEach(a=>{if(a.hostname==="127.0.0.1") a.removeAttribute("href")})""")
 p.evaluate('document.fonts.ready')
 assert p.evaluate('document.body.scrollWidth')==360
 assert p.evaluate('[...document.images].every(i=>i.naturalWidth>0)')
 from publishing import pdf
 pdf(Path('public/research/paper1'))
 p.goto('http://127.0.0.1:3000/research/paper1/review.html')
 p.pdf(path='public/research/paper1/review.pdf',prefer_css_page_size=True,print_background=True)
 p.goto('http://127.0.0.1:3000/research/paper1/units.html')
 p.pdf(path='public/research/paper1/units.pdf',prefer_css_page_size=True,print_background=True)
