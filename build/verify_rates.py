"""Check the IT rate card in rates.py against the six rendered website files and the IT Rate Card PDF.

Run: python3 verify_rates.py   (from _build). Exit code 1 on any mismatch.
Checks: every rates.py string appears in each target; no stale figures or wording; no dashes in copy;
the card appears only on it.html and bruce/index.html.
"""
import ast, re, html, os, sys, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
PDF = "/workspace/Magaya Advisory/3 Working/IT Rate Card/Magaya Advisory | IT Rate Card.pdf"
SKIP = {"CTA_HREF"}
tree = ast.parse(open(os.path.join(HERE, "rates.py"), encoding="utf8").read())
strs = []
for n in tree.body:
    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id.isupper() and n.targets[0].id not in SKIP:
        for s in ast.walk(n.value):
            if isinstance(s, ast.Constant) and isinstance(s.value, str): strs.append(s.value)
ns = lambda t: re.sub(r"\s+", "", t)
STALE = ["15.5%", "Full managed service", "1 month free", "30-60 days", "$25 - $50", "$50 - $120", "$120 - $250+", "Advisory or custom", "Basic Care or Growth", " - $"]
DASH = re.compile(r"[\u2012\u2013\u2014\u2015]|\s-\s|\d-\d")
fail = 0

def check(label, text):
    global fail
    t = ns(text)
    miss = [s for s in strs if ns(s) not in t]
    stale = [s for s in STALE if s in text]
    dashes = [text[max(0, m.start()-20):m.end()+20] for m in DASH.finditer(text)]
    ok = not (miss or stale or dashes)
    fail += 0 if ok else 1
    print(f"{label}: {len(strs)} strings, missing {len(miss)}, stale {len(stale)}, dashes {len(dashes)} -> {'OK' if ok else 'FAIL'}")
    for m in miss: print("   MISSING:", m)
    for m in stale: print("   STALE:", m)
    for m in dashes: print("   DASH:", repr(m))

pat = re.compile(r'<section class="rates-section".*?</section>', re.S)
for n in (1, 2, 3):
    for f in ("it.html", "bruce/index.html"):
        p = os.path.join(CODE, f"Option {n}", f)
        seg = pat.findall(open(p, encoding="utf8").read())
        if len(seg) != 1:
            print(f"Option {n}/{f}: rates section count {len(seg)} -> FAIL"); fail += 1; continue
        check(f"Option {n}/{f}", html.unescape(re.sub(r"<[^>]+>", " ", seg[0])))
pdf = subprocess.run(["pdftotext", "-raw", PDF, "-"], capture_output=True, text=True).stdout
check("IT Rate Card PDF", pdf.replace("\uf0b7", " "))
for n in (1, 2, 3):
    for f in glob.glob(os.path.join(CODE, f"Option {n}", "**", "*.html"), recursive=True):
        rel = os.path.relpath(f, os.path.join(CODE, f"Option {n}"))
        if rel in ("it.html", os.path.join("bruce", "index.html")): continue
        if "Magaya Advisory, IT Arm" in open(f, encoding="utf8", errors="ignore").read():
            print("CARD ON UNEXPECTED PAGE:", n, rel); fail += 1
print("RESULT:", "ALL OK" if fail == 0 else f"{fail} FAILURES")
sys.exit(1 if fail else 0)
