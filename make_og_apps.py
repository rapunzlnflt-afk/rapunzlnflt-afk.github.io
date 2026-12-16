"""Generate per-app link-preview cards (1200x630) for the five CleartrackApps apps.

Same visual language as assets/og-image.png: Cloud gray gradient ground, Zodiak headline,
General Sans body, pill chips, cleartrack logo top-left. Each app gets its own
background tint so the five cards are distinguishable at a glance.

Copy is taken verbatim from the APPS list in build.py -- nothing invented.

Run:  python3 make_og_apps.py
Out:  assets/og-pawfolio.png, og-medical-records.png, og-budget-tracker.png,
      og-puzzle-pig.png, og-cosmetic-surgery-planner.png, og-bootstraps.png
"""
import pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).parent

APPS = [
    dict(slug="pawfolio", name="Pawfolio", tag="Pet care",
         who="For pet owners who want every vet detail in one place.",
         tint="#f3ead6", tint2="#e8f0e6", price="Free, no ads"),
    dict(slug="medical-records", name="Medical Records Keeper", tag="Family health",
         who="For families and caregivers juggling more than one person's health.",
         tint="#e2eef6", tint2="#eef0f7"),
    dict(slug="budget-tracker", name="Budget Tracker", tag="Money",
         who="For anyone who wants a budget that stays on their own phone.",
         tint="#e3efe6", tint2="#f2eeda"),
    dict(slug="puzzle-pig", name="Puzzle Pig", tag="Kids &amp; chores",
         who="For parents teaching kids to earn, save, and give.",
         tint="#ece7f7", tint2="#f7e9ef"),
    dict(slug="cosmetic-surgery-planner", name="Cosmetic Surgery Planner", tag="Planning",
         who="For anyone planning a procedure and saving up for it.",
         tint="#f6e9f0", tint2="#eae9f6"),
    dict(slug="bootstraps", name="Bootstraps", tag="Savings goals",
         who="For anyone saving up, one box at a time.",
         tint="#ede8df", tint2="#e6ece9",
         # Brighter boot icon from the demo/app 1.7.5 / 1.8.6 (assets/icons/bootstraps-512.png).
         icon="./assets/icons/bootstraps-512.png"),
]

# Optional: pass slugs to regenerate only those cards, e.g. python3 make_og_apps.py bootstraps
import sys
if sys.argv[1:]:
    APPS = [a for a in APPS if a["slug"] in sys.argv[1:]]

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<style>
  * {{ margin:0; box-sizing:border-box; }}
  body {{ width:1200px; height:630px; background:#f5f6f8; font-family:'General Sans',sans-serif;
         color:#24272b; padding:74px 80px; display:flex; flex-direction:column;
         justify-content:space-between; position:relative;
         background-image: linear-gradient(160deg,#fafbfc 0%,#f5f6f8 40%,#eceff3 75%,#e6e9ee 100%); }}
  .top {{ display:flex; align-items:center; gap:20px; }}
  .top img.logo {{ width:206px; height:auto; display:block; }}
  h1 {{ font-family:'Zodiak',serif; font-size:{size}px; line-height:1.06;
       letter-spacing:-.025em; max-width:17ch; font-weight:700; }}
  p.sub {{ margin-top:22px; font-size:26px; color:#5d636c; max-width:34ch; }}
  .row {{ display:flex; gap:14px; align-items:center; flex-wrap:wrap; }}
  .chip {{ font-size:21px; font-weight:500; padding:10px 20px; border-radius:999px;
          border:1.5px solid #d0d4db; color:#3c4148; background:#ffffff; }}
  .chip.lead {{ background:linear-gradient(135deg,#7f9d94,#5e7c73 55%,#4f6b63); border-color:#5e7c73; color:#ffffff; font-weight:600;
               box-shadow:0 4px 12px rgba(79,107,99,.25); }}
  img.appicon {{ position:absolute; right:96px; top:50%; transform:translateY(-50%);
                width:300px; height:300px; border-radius:66px;
                box-shadow:0 18px 40px rgba(36,39,43,.22); }}
</style></head>
<body>
  {icon_html}
  <div class="top">
    <img class="logo" src="./assets/logo.png" alt="Cleartrack Apps">
  </div>
  <div>
    <h1>{name}</h1>
    <p class="sub">{who}</p>
  </div>
  <div class="row">
    <div class="chip lead">{tag}</div>
    <div class="chip">No signal needed</div>
    <div class="chip">No app store</div>
    <div class="chip">{price}</div>
  </div>
</body></html>
"""

tmp = D / "_og_app_tmp.html"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    for a in APPS:
        # Long names need a smaller headline so they stay on two lines.
        size = 66 if len(a["name"]) <= 14 else (58 if len(a["name"]) <= 24 else 54)
        tmp.write_text(TEMPLATE.format(size=size, icon_html=(f'<img class="appicon" src="{a["icon"]}" alt="">' if a.get("icon") else ""), **{"price": "Pay once", **{k: v for k, v in a.items() if k != "icon"}}), encoding="utf-8")
        pg.goto(tmp.as_uri())
        pg.wait_for_timeout(2500)
        out = D / f"assets/og-{a['slug']}.png"
        pg.screenshot(path=str(out))
        print(f"wrote {out.name}")
    b.close()
tmp.unlink(missing_ok=True)
print("done")
