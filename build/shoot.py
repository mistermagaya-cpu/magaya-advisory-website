import sys, os
from playwright.sync_api import sync_playwright
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS=os.path.join(OUT,"Screenshots"); os.makedirs(SHOTS,exist_ok=True)
pages=sys.argv[1:] or ["index.html"]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    for n in (1,2,3):
        for page in pages:
            for kind,vp,scale in (("Desktop",{"width":1440,"height":900},1),("Mobile",{"width":390,"height":844},2)):
                ctx=b.new_context(viewport=vp,device_scale_factor=scale,is_mobile=(kind=="Mobile"),has_touch=(kind=="Mobile"))
                pg=ctx.new_page(); pg.goto("file://"+os.path.join(OUT,f"Option {n}",page)); pg.wait_for_timeout(400)
                # check horizontal overflow
                ov=pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if ov>0: print("OVERFLOW",n,page,kind,ov)
                if page=="index.html": name=f"Magaya Advisory | Website Option {n} {kind} | v1.png"; path=os.path.join(SHOTS,name)
                else: path=f"/tmp/shots/{n}-{kind}-{page}.png"; os.makedirs("/tmp/shots",exist_ok=True)
                pg.screenshot(path=path,full_page=True); ctx.close()
    b.close()
print("done")
