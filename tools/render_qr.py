"""Renders the QR code SVG as a 1200px PNG and draws the 1080x1350 'Scan to get Airheads Lite' card.
Usage: python3 tools/render_qr.py   (after tools/make_qr.py marketing/qr)"""
import asyncio, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'marketing' / 'qr'
from playwright.async_api import async_playwright
P='file:///home/claude/airheads-lite-website/public/'
svg=(OUT / 'airheads-lite-qr.svg').as_uri()
CARD=f'''<!doctype html><html><head><style>
@font-face{{font-family:Archivo;src:url({P}fonts/archivo.woff2)}}@font-face{{font-family:Urbanist;src:url({P}fonts/urbanist.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{margin:0}}
.c{{width:1080px;height:1350px;background:#0C1926;color:#fff;font-family:Archivo;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.mark{{display:flex;align-items:flex-end;gap:16px}}.mark img{{height:62px}}.mark b{{font-family:Urbanist;font-weight:800;font-size:46px;line-height:1;color:#9CBA3D;margin-bottom:9px}}
.p{{margin-top:72px;padding:28px;background:#fff;border-radius:6px;box-shadow:16px 16px 0 #9CBA3D}}.p img{{display:block;width:600px;height:600px}}
h1{{margin-top:84px;font-family:Urbanist;font-weight:800;font-size:64px;line-height:1.05;text-align:center}}
p{{margin-top:22px;font-size:30px;color:#B9C0D4}}
</style></head><body><div class="c"><div class="mark"><img src="{P}assets/airheads-logo-white.svg"><b>Lite</b></div>
<div class="p"><img src="{svg}" alt=""></div><h1>Scan to get Airheads Lite</h1><p>lite.airheads.app/get</p></div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        pg=await b.new_page()
        pathlib.Path('/tmp/qr.html').write_text(f'<body style="margin:0"><img src="{svg}" style="display:block;width:1200px;height:1200px"></body>')
        await pg.set_viewport_size({'width':1200,'height':1200}); await pg.goto('file:///tmp/qr.html'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(OUT / 'airheads-lite-qr.png'))
        pathlib.Path('/tmp/card.html').write_text(CARD)
        await pg.set_viewport_size({'width':1080,'height':1350}); await pg.goto('file:///tmp/card.html'); await pg.wait_for_timeout(600)
        await pg.screenshot(path=str(OUT / 'airheads-lite-qr-card.png'))
        await b.close()
asyncio.run(main())
