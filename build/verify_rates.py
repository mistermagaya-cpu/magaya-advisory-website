"""Check every string of the final IT rate card appears on /bruce/ and it.html, and nowhere else."""
import ast, re, html, os, sys, glob
SRC="/workspace/Magaya Advisory/3 Working/IT Rate Card/gen_final.py"
OPT="/workspace/Magaya Advisory/2 Website/Code/Option 2"
tree=ast.parse(open(SRC).read())
strs=set()
for n in ast.walk(tree):
    if isinstance(n,ast.Constant) and isinstance(n.value,str):
        s=n.value.strip()
        if len(s)>=3 and not s.startswith(("/workspace","Table","List","Normal","Montserrat","clear","auto","093029","w:","Magaya Advisory | IT Rate Card","Magaya Advisory  |","Logo")) and s not in ("RATE CARD  |  IT SERVICES",) and not s.endswith(".docx") and "ZIMRA" != s and not s.startswith("\n"):
            strs.add(s)
strs.add("RATE CARD | IT SERVICES")
norm=lambda t: re.sub(r"\s+"," ",html.unescape(t)).strip()
def text(path):
    t=open(path,encoding="utf8").read()
    t=re.sub(r"<(script|style)[\s\S]*?</\1>"," ",t); t=re.sub(r"<[^>]+>"," ",t)
    t=norm(t); return re.sub(r"\s+([,.;:)])",r"\1",t.replace("( ","("))
def nospace(s): return re.sub(r"\s+","",s)
targets={"bruce":OPT+"/bruce/index.html","it":OPT+"/it.html"}
skip_known={"Custom platforms"}  # none
for k,pth in targets.items():
    tx=nospace(text(pth)); miss=[s for s in sorted(strs) if nospace(norm(s)) not in tx]
    print(k,"strings checked",len(strs),"missing",len(miss)); [print("  MISSING:",m) for m in miss]
# other pages must not carry the card
sentinels=["Magaya Advisory, IT Arm","Business systems setup packages","$95 per hour","Starter / AI Website"]
for f in glob.glob(OPT+"/**/*.html",recursive=True)+glob.glob(OPT+"/*.xml")+glob.glob(OPT+"/*.txt"):
    t=open(f,encoding="utf8",errors="ignore").read()
    hit=[s for s in sentinels if s in t]
    if hit: print("CONTAINS CARD:",os.path.relpath(f,OPT),len(hit))
print("prices.html exists:",os.path.exists(OPT+"/prices.html"), "| 'rates' in sitemap:", "rate" in open(OPT+"/sitemap.xml").read().lower() if os.path.exists(OPT+"/sitemap.xml") else "no sitemap")
