import os
from playwright.sync_api import sync_playwright
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH=os.path.join(OUT,"Screenshots")
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    for page in ["index.html","contact.html"]:
        for kind,vp,sc in (("Desktop",{"width":1440,"height":900},1),("Mobile",{"width":390,"height":844},2)):
            ctx=b.new_context(viewport=vp,device_scale_factor=sc,is_mobile=kind=="Mobile",has_touch=kind=="Mobile"); pg=ctx.new_page()
            pg.goto("file://"+os.path.join(OUT,"Option 2",page)); pg.wait_for_timeout(600)
            ov=pg.evaluate("document.documentElement.scrollWidth-window.innerWidth")
            if ov>0: print("OVERFLOW",page,kind,ov)
            path=os.path.join(SH,f"Magaya Advisory | Website Option 2 KEEP {kind} | v2.png") if page=="index.html" else f"/tmp/shots/v2-{kind}-{page}.png"
            pg.screenshot(path=path,full_page=True); ctx.close()
    ctx=b.new_context(viewport={"width":360,"height":800}); pg=ctx.new_page()
    import glob
    for f in glob.glob(OUT+"/Option 2/*.html"):
        pg.goto("file://"+f); ov=pg.evaluate("document.documentElement.scrollWidth-window.innerWidth")
        if ov>0: print("OVERFLOW360",f,ov)
    b.close()
print("done")
