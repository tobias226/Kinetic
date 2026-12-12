from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from core.styles import CSS
from core.motion import energy_fibre_backdrop

preview_css='<style>body{margin:0;background:#071321;color:#ecf5ff;font:14px sans-serif}'+CSS[CSS.index('/* KINETIC v9.1'):].replace('</style>','')+'</style>'
html='<!doctype html><html><head><meta charset="utf-8"/>'+preview_css+'</head><body style="padding:36px;background:#071321;color:#ecf5ff;font:14px sans-serif;min-height:100vh"><main style="max-width:1320px;margin:auto"><h2>Opportunity Overview</h2>'+energy_fibre_backdrop()+'<div style="padding:20px;border:1px solid #3d5772;border-radius:12px;background:#0b253f;">Investment pipeline / Explore relationships / Assess value</div></main></body></html>'
(ROOT/'docs/previews/kinetic-v9.1-energy-fibres-preview.html').write_text(html,encoding='utf8')
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for label,w,h in [('desktop',1280,750),('mobile',390,670)]:
  page=b.new_page(viewport={'width':w,'height':h})
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html,wait_until='load')
  page.wait_for_timeout(500)
  band=page.locator('.kinetic-fibre-field')
  props=band.evaluate('(e)=>{const s=getComputedStyle(e);return {h:e.getBoundingClientRect().height,display:s.display,visibility:s.visibility,opacity:s.opacity,position:s.position,svg:e.querySelector("svg")!==null, paths:e.querySelectorAll("path").length}}')
  page.screenshot(path=str(ROOT/f'docs/previews/kinetic-v9.1-energy-fibres-{label}.png'),full_page=True)
  print(label,props,'errors',errors)
  page.close()
 b.close()
