#!/usr/bin/env python3
"""Checks the checkout switch. Works on a copy, never on the real pages.

  python3 test_checkout.py
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).parent
LS = "https://cleartrackapps.lemonsqueezy.com/checkout/buy/"
# Written out again on purpose: the live links as of January 1, 2027.
TODAY = {
    "go/pawfolio": [LS + "7c9c2303-cea0-4a31-9526-138981e4d0df"],
    "go/medrecords-max": [LS + "ac094b3b-9ed8-4571-a7d7-a538aff71666"],
    "go/medrecords-care": [LS + "aed5235d-4f96-402a-b722-29dbd1dc6c53"],
    "go/budget-tracker": [LS + "1848a045-1796-469e-b94f-9794ce67aeb0"],
    "go/puzzle-pig": [LS + "36bed46c-39ae-42e7-ae4a-8b67824589f8"],
    "go/puzzle-pig-etsy": [LS + "36bed46c-39ae-42e7-ae4a-8b67824589f8"],
    "go/cosmetic-surgery-planner": [LS + "e232c3b3-cbca-4522-b41c-00c064ebc46b"],
    "go/bootstraps": [LS + "44efa96d-0b90-42a8-be25-29916f6e095e"],
    "lfa": [LS + "ac094b3b-9ed8-4571-a7d7-a538aff71666?checkout[discount_code]=LFA",
            LS + "4490df6c-fd66-4f99-86ab-a511ec51eb10?enabled=2315392&checkout[discount_code]=LFA",
            LS + "7c9c2303-cea0-4a31-9526-138981e4d0df?checkout[discount_code]=LFA"],
}
PAGES = [*TODAY, "budget", "cosmetic-surgery-planner", "savings"]


def copy():
    d = pathlib.Path(tempfile.mkdtemp()) / "site"
    shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns(".git", "assets", "__pycache__"))
    return d


def snap(d):
    return {str(p.relative_to(d)): p.read_bytes() for p in d.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def run(d, *args):
    return subprocess.run([sys.executable, *args], cwd=d, capture_output=True, text=True)


def filled(provider="stripe"):
    cfg = json.loads((ROOT / "checkout.json").read_text())
    for mode, pre in (("live", ""), ("sandbox", "test_")):
        for i, row in enumerate(cfg["stripe"][mode].values()):
            row.update(product=f"prod_FAKE{mode}{i:03d}", price=f"price_FAKE{mode}{i:03d}", link=f"https://buy.stripe.com/{pre}FAKE{mode}{i:03d}")
    cfg["provider"] = provider
    return cfg


def save(d, cfg):
    (d / "checkout.json").write_text(json.dumps(cfg) if isinstance(cfg, dict) else cfg)


n = 0
def check(name, ok):
    global n
    print("ok  " if ok else "FAIL", name)
    if not ok:
        sys.exit(1)
    n += 1


cfg0 = json.loads((ROOT / "checkout.json").read_text())
if cfg0["provider"] == "lemonsqueezy":
    for page, links in TODAY.items():
        text = (ROOT / page / "index.html").read_text()
        check(f"today's link on /{page}/", set(re.findall(r'https://[a-z]+\.lemonsqueezy\.com/[^"]+', text)) | set(re.findall(r"url=(https://[^\"]+)", text)) == set(links))

d = copy(); save(d, filled("lemonsqueezy")); run(d, "checkout.py", "--apply"); before = snap(d)
r = run(d, "checkout.py", "--apply")
check("switch off: rebuilding changes nothing", r.returncode == 0 and snap(d) == before)
if cfg0["provider"] == "lemonsqueezy":
    check("switch off: rebuilt pages match the committed pages", all((d / p / "index.html").read_bytes() == (ROOT / p / "index.html").read_bytes() for p in PAGES))

blank = json.loads(json.dumps(cfg0)); blank["provider"] = "stripe"
for row in blank["stripe"]["live"].values():
    row.update(product=None, price=None, link=None)
bad = {"every id missing": blank, "unknown provider": filled("paypal")}
for offer in cfg0["stripe"]["live"]:
    for field in ("product", "price", "link"):
        c = filled(); c["stripe"]["live"][offer][field] = None; bad[f"{offer} {field} missing"] = c
c = filled(); c["stripe"]["live"]["budget-tracker"]["link"] = "https://buy.stripe.com/test_FAKE0000"; bad["sandbox link in live"] = c
c = filled(); c["stripe"]["live"]["budget-tracker"]["link"] = "https://example.com/FAKE00000"; bad["link to another site"] = c
c = filled(); c["stripe"]["live"]["budget-tracker"]["product"] = "prod_REPLACE_ME"; bad["placeholder"] = c
c = filled(); c["stripe"]["live"]["max-yearly"]["link"] = c["stripe"]["live"]["max-monthly"]["link"]; bad["same link twice"] = c
bad["a secret key pasted in"] = json.dumps(filled("lemonsqueezy")).replace("prod_FAKElive000", "sk_" + "live_FAKE")
d = copy(); stuck = []
for name, c in bad.items():
    save(d, c); before = snap(d)
    for cmd in (["checkout.py", "--apply"], ["build.py", "--go"], ["build_lfa.py"], ["build_budget.py"]):
        r = run(d, *cmd)
        if r.returncode == 0 or "STOP" not in r.stderr or snap(d) != before:
            stuck.append(name)
check(f"Stripe refused, no page changed, in all {len(bad)} incomplete or wrong setups {stuck}", not stuck)

d = copy(); save(d, filled()); r = run(d, "checkout.py", "--apply")
check("complete ids: Stripe turns on", r.returncode == 0)
text = {p: (d / p / "index.html").read_text() for p in PAGES}
check("Stripe on: no Lemon Squeezy link, script or wording left", not [p for p, t in text.items() if re.search("lemon|lmsqueezy", t, re.I)])
live = filled()["stripe"]["live"]
for page, offers in {"go/pawfolio": ["pawfolio-yearly", "pawfolio-monthly"], "go/medrecords-max": ["max-yearly", "max-monthly"], "go/medrecords-care": ["care-monthly", "care-yearly"],
                     "go/budget-tracker": ["budget-tracker"], "go/puzzle-pig": ["puzzle-pig"], "go/puzzle-pig-etsy": ["puzzle-pig"],
                     "go/cosmetic-surgery-planner": ["cosmetic-surgery-planner"], "go/bootstraps": ["bootstraps"], "lfa": ["max-yearly", "care-yearly", "pawfolio-yearly"]}.items():
    want = {live[o]["link"] + ("?prefilled_promo_code=LFA" if page == "lfa" else "") for o in offers}
    check(f"Stripe on: /{page}/ sells exactly {', '.join(offers)}", set(re.findall(r'https://buy\.stripe\.com/[^";]+', text[page])) == want)
check("product map prints 10 rows with no placeholder", (lambda r: r.returncode == 0 and r.stdout.count("prod_FAKElive") == 10)(run(d, "checkout.py", "--sql", "live")))
changed = [p for p, b in snap(d).items() if (ROOT / p).exists() and (ROOT / p).read_bytes() != b and p != "checkout.json"]
check("Stripe on: only checkout pages change", sorted(changed) == sorted(f"{p}/index.html" for p in PAGES))
save(d, filled("lemonsqueezy")); run(d, "checkout.py", "--apply")
check("undo: every page goes back exactly", all((d / p / "index.html").read_bytes() == (ROOT / p / "index.html").read_bytes() for p in PAGES))
print(n, "checks passed")
