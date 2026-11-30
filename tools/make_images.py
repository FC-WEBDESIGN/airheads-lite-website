#!/usr/bin/env python3
"""Draws the share image (1200x630) and the home-screen icon (180x180) with a headless browser.
Usage: python3 tools/make_images.py   (needs Playwright and Chrome; run only when the artwork changes)"""
import asyncio, os, pathlib
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / 'public'
FONTS = f'''<style>
@font-face{{font-family:Archivo;src:url({(PUB/'fonts/archivo.woff2').as_uri()}) format("woff2");font-weight:100 900}}
@font-face{{font-family:Urbanist;src:url({(PUB/'fonts/urbanist.woff2').as_uri()}) format("woff2");font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{margin:0}}
</style>'''
A = lambda n: (PUB / 'assets' / n).as_uri()
cells = ''.join(f'<span style="background:{"rgba(156,186,61,.18)" if i in (5,19,30,44,57) else "transparent"};border-color:{"rgba(156,186,61,.4)" if i in (5,19,30,44,57) else "rgba(185,192,212,.09)"}"></span>' for i in range(60))
SHARE = f'''<!doctype html><html><head>{FONTS}<style>
.c{{position:relative;width:1200px;height:630px;overflow:hidden;background:#0C1926;color:#fff;font-family:Archivo,sans-serif}}
.g{{position:absolute;inset:0;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:repeat(5,1fr)}}
.g span{{justify-self:center;align-self:center;width:30px;height:30px;border:1.5px solid;border-radius:6px}}
.mark{{position:absolute;left:72px;top:64px;display:flex;align-items:flex-end;gap:12px}}
.mark img{{height:40px}} .mark b{{font-family:Urbanist;font-weight:800;font-size:30px;line-height:1;color:#9CBA3D;margin-bottom:5px}}
h1{{position:absolute;left:72px;top:170px;width:640px;font-family:Urbanist;font-weight:800;font-size:66px;line-height:1.02}}
p{{position:absolute;left:72px;top:440px;width:600px;font-size:26px;line-height:1.35;color:#D2D8E3}}
.ph{{position:absolute;right:96px;top:84px;width:300px;height:610px;padding:12px;background:#0C1926;border:2px solid #F1F3EE;border-radius:42px;box-shadow:10px 10px 0 #9CBA3D}}
.sc{{height:100%;padding:34px 14px;display:flex;flex-direction:column;gap:9px;background:#F1F3EE;color:#0C1926;border-radius:31px;font-family:Archivo}}
.t{{font-family:Urbanist;font-weight:800;font-size:26px}} .s{{font-family:Urbanist;font-weight:800;font-size:15px}}
.fu{{padding:10px 12px;background:#fff;border:1.5px solid #0C1926;border-radius:6px;font-size:14px}}
.fu i{{font-style:normal;float:right;font-size:12px;font-weight:700;color:#4A5166}} .fu i.l{{color:#B3261E}}
.fu small{{display:block;margin-top:3px;font-size:13px;color:#4A5166}}
.b{{margin-top:8px;display:flex;gap:6px}} .b span{{padding:5px 12px;border:1.5px solid #0C1926;border-radius:6px;font-size:12px;font-weight:700;background:#fff}} .b span:first-child{{background:#9CBA3D}}
</style></head><body><div class="c"><div class="g">{cells}</div>
<div class="mark"><img src="{A('airheads-logo-white.svg')}"><b>Lite</b></div>
<h1>The CRM app for small businesses run from a phone</h1>
<p>Customers, follow-ups, diary and deals, with Scout to do the admin</p>
<div class="ph"><div class="sc"><div class="t">Today</div><div style="margin-top:-4px;font-size:13px;color:#4A5166">Monday 30 November</div>
<div class="s">Overdue</div><div class="fu"><b>Priya Shah</b><i class="l">Was due Friday</i><small>Chase the quote</small><div class="b"><span>Call</span><span>WhatsApp</span></div></div>
<div class="s">Follow-ups today</div><div class="fu"><b>Dave Marsh</b><i>14:00</i><small>Call about the kitchen rewire</small><div class="b"><span>Call</span><span>WhatsApp</span></div></div>
</div></div></div></body></html>'''
ICON = f'''<!doctype html><html><head>{FONTS}</head><body><div style="width:180px;height:180px;background:#0C1926;display:flex;align-items:center;justify-content:center">
<img src="{A('airheads-helmet-white.svg')}" style="width:112px"></div></body></html>'''
async def shot(pg, doc, w, h, out):
    p = pathlib.Path('/tmp') / (out + '.html'); p.write_text(doc)
    await pg.set_viewport_size({'width': w, 'height': h}); await pg.goto(p.as_uri()); await pg.wait_for_timeout(600)
    await pg.screenshot(path=str(PUB / 'assets' / out), clip={'x': 0, 'y': 0, 'width': w, 'height': h})
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page()
        await shot(pg, SHARE, 1200, 630, 'lite-share.png')
        await shot(pg, ICON, 180, 180, 'apple-touch-icon.png')
        await b.close()
asyncio.run(main())
