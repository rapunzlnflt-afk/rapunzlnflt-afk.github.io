#!/usr/bin/env python3
"""Generates /savings-goal-tracker-printable/index.html: free printable savings
goal trackers (fill-in box grids) with a nudge to Bootstraps. PDFs come from
make_savings_printable.py. Re-run after build.py; writes only into its folder.
"""
import pathlib


ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "savings-goal-tracker-printable"
URL = "https://cleartrackapps.com/savings-goal-tracker-printable/"
APP = "https://cleartrackapps.com/savings/?src=printable-page"
DEMO = "https://cleartrackapps.com/bootstraps-demo/?ref=printable-page"
TIP_LINK = "https://cleartrackapps.com/savings/?src=printable-tip"

from ct_beacon import CF_BEACON

TITLE = "Free Printable Savings Goal Tracker \u2013 Fill-In Box Grid"
DESC = ("Print a free savings goal tracker. Color in one box each time you save and watch the page fill up. "
        "$1,000 emergency fund, $500 goal or a blank grid. PDF, no signup.")

DOWNLOADS = [
    ("emergency-fund-savings-tracker.pdf", "$1,000 emergency fund", "100 boxes of $10, with a running total at the end of each row."),
    ("500-savings-goal-tracker.pdf", "$500 savings goal", "50 bigger boxes of $10. A good first goal."),
    ("blank-savings-goal-tracker.pdf", "Blank grid", "100 boxes. Write in your own goal and how much each box is worth."),
]

HOW = [
    ("Write what you're saving for at the top.",
     "A name for the goal makes it easier to keep going, for example \u201cCar repairs\u201d or \u201cBeach trip.\u201d"),
    ("Set the money aside first.",
     "Move it to savings, put it in an envelope, or drop it in a jar."),
    ("Color in the next box.",
     "Start at box 1 and go in order, so you can see how far you've come at a glance."),
    ("Check the Saved column.",
     "Each row ends with the total you've reached when that row is full."),
    ("Using the blank grid?",
     "Divide your goal by 100 to get each box's amount. A $2,000 goal is $20 a box."),
]

TIPS = [
    ("Pick an amount you can repeat.",
     "Small boxes you fill often feel better than big ones you rarely reach."),
    ("Save on payday.",
     "Set aside the money the day it comes in, before it gets spent."),
    ("Keep the sheet where you'll see it.",
     "On the fridge or inside a cabinet door, so every filled box is a small reminder."),
    ("Fill extra boxes when you can.",
     "Birthday money, a refund or a side job can fill several boxes at once."),
    ("Start an emergency fund first.",
     "Having $500 to $1,000 set aside can turn a surprise bill into a small problem."),
]

FAQ = [
    ("Is this really free?",
     "Yes. No signup and no email. Download it, print it, and start coloring."),
    ("Which one should I download?",
     "The $1,000 emergency fund if you're building a cushion. The $500 goal for a quicker win. The blank grid "
     "for any other goal, such as a trip, a holiday or a car repair."),
    ("What size does it print?",
     "Portrait, on US letter paper. It also fits on A4 if you choose Fit to page when printing."),
    ("Can I use it for more than one goal?",
     "Yes. Print one sheet for each goal and write its name at the top."),
    ("Is there an app that does this?",
     "Bootstraps is a savings goal tracker app from CleartrackApps. Add an amount and the boxes fill in for you, "
     "and it shows what to set aside each payday. It works offline with no bank login. It costs $4.99 once, "
     "plus VAT in the UK &amp; EU, with no subscription, and you can try the free demo first. This printable "
     "stays free."),
]


def lis(items):
    return "\n".join(f'        <li><strong>{t}</strong> {d}</li>' for t, d in items)


def faq_items():
    return "\n".join(
        f'''      <details class="faq-item"><summary>{q}<span class="chev" aria-hidden="true">&#9662;</span></summary><p>{a}</p></details>'''
        for q, a in FAQ)


def downloads():
    return "\n".join(
        f'''        <a class="dl" href="{f}" download>
          <span class="dl-k">{k}</span><span class="dl-d">{d}</span><span class="dl-go">Download &darr;</span>
        </a>''' for f, k, d in DOWNLOADS)


PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#f5f6f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15181e" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="Free printable savings goal tracker">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/savings-goal-tracker-printable/emergency-fund-savings-tracker-preview.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../assets/favicon-180.png" sizes="180x180">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<link rel="stylesheet" href="../base.css?v=20261014g">
<link rel="stylesheet" href="../style.css?v=20261014g">
<style>
  /* Bootstraps sage. */
  body.ps-page {{
    --color-bg: #f5f6f8; --color-bg-alt: #eceff3; --color-surface: #ffffff; --color-surface-2: #f7f8fa;
    --color-border: #e2e4e8; --color-border-strong: #d0d4db; --color-text: #24272b; --color-text-muted: #5d636c;
    --color-primary: #456454; --color-primary-hover: #3a5547; --color-focus: #456454;
    --accent-pawfolio: #456454; --accent-pawfolio-soft: #e7efe9;
    background-color: var(--color-bg);
    background-image: var(--page-grad); background-attachment: fixed;
  }}
  [data-theme='dark'] body.ps-page {{
    --color-bg: #15181e; --color-bg-alt: #1b2029; --color-surface: #1e232c; --color-surface-2: #232934;
    --color-border: #333b49; --color-border-strong: #424b5b; --color-text: #dde2ea; --color-text-muted: #9aa3b2;
    --color-primary: #9dbcb2; --color-primary-hover: #b4cfc6; --color-focus: #9dbcb2;
    --accent-pawfolio: #9dbcb2; --accent-pawfolio-soft: #22302c; background-image: var(--page-grad);
  }}
  @media (prefers-color-scheme: dark) {{
    :root:not([data-theme='light']) body.ps-page {{
      --color-bg: #15181e; --color-bg-alt: #1b2029; --color-surface: #1e232c; --color-surface-2: #232934;
      --color-border: #333b49; --color-border-strong: #424b5b; --color-text: #dde2ea; --color-text-muted: #9aa3b2;
      --color-primary: #9dbcb2; --color-primary-hover: #b4cfc6; --color-focus: #9dbcb2;
      --accent-pawfolio: #9dbcb2; --accent-pawfolio-soft: #22302c; background-image: var(--page-grad);
    }}
  }}
  body.ps-page .site-head {{ background: color-mix(in srgb, var(--color-bg) 92%, transparent); }}
  body.ps-page .ps-alt, body.ps-page .faq {{ background: color-mix(in srgb, var(--color-bg-alt) 45%, transparent); }}
  .ps-hero {{ padding: clamp(1.5rem, 4vw, 2.5rem) 0 1rem; text-align: center; }}
  .ps-hero h1 {{ font-family: Zodiak, Georgia, serif; font-weight: 700;
    font-size: clamp(1.85rem, 5.4vw, 3rem); letter-spacing: -.02em; max-width: 20ch; margin: .4rem auto 0; }}
  .ps-lede {{ max-width: 48ch; margin: .9rem auto 0; font-size: clamp(1rem, 2.2vw, 1.1rem); opacity: .82; }}
  .ps-sec {{ padding: clamp(2rem, 5vw, 3.5rem) 0; }}
  .ps-h2 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; letter-spacing: -.015em;
    font-size: clamp(1.5rem, 4vw, 2.2rem); max-width: 26ch; }}
  .ps-sub {{ max-width: 52ch; margin-top: .6rem; opacity: .78; }}
  .ps-actions {{ display: flex; flex-wrap: wrap; gap: .7rem; justify-content: center; margin-top: 1.4rem; }}
  .ps-note {{ margin-top: .8rem; font-size: .9rem; opacity: .62; text-align: center; }}
  .ps-list {{ max-width: 58ch; margin: 1.2rem 0 0; padding-left: 1.2rem; display: grid; gap: .7rem; }}
  ol.ps-list {{ padding-left: 1.4rem; }}
  .ps-cta {{ max-width: 40rem; margin: 0 auto; text-align: center; }}
  /* The chart preview */
  .chart-fig {{ max-width: 34rem; margin: 1.4rem auto 0; }}
  .chart-fig a {{ display: block; }}
  .chart-fig img {{ width: 100%; height: auto; display: block; background: #fff;
    border: 1px solid var(--color-border); border-radius: 6px; box-shadow: 0 6px 24px rgba(0,0,0,.08); }}
  .chart-fig figcaption {{ margin-top: .6rem; font-size: .85rem; color: var(--color-text-muted); text-align: center; }}
  /* Download cards */
  .dls {{ display: grid; gap: .8rem; max-width: 60rem; margin: 1.6rem auto 0; grid-template-columns: 1fr; }}
  @media (min-width: 720px) {{ .dls {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }} }}
  .dl {{ display: flex; flex-direction: column; gap: .3rem; padding: 1rem 1.1rem; text-decoration: none;
    color: var(--color-text); background: var(--color-surface); border: 1px solid var(--color-border);
    border-radius: var(--radius-lg, 12px); transition: border-color .15s, transform .15s; }}
  .dl:hover {{ border-color: var(--accent-pawfolio); transform: translateY(-1px); }}
  .dl:focus-visible {{ outline: 2px solid var(--accent-pawfolio); outline-offset: 2px; }}
  .dl-k {{ font-weight: 600; font-size: 1.05rem; }}
  .dl-d {{ font-size: .92rem; color: var(--color-text-muted); }}
  .dl-go {{ margin-top: auto; padding-top: .3rem; font-weight: 600; color: var(--accent-pawfolio); }}
  /* Bootstraps nudge under the downloads */
  .ps-text {{ max-width: 60rem; margin: 1.4rem auto 0; padding: 1rem 1.1rem; border-radius: var(--radius, 8px);
    background: var(--accent-pawfolio-soft); border: 1px solid color-mix(in srgb, var(--accent-pawfolio) 25%, transparent); }}
  .ps-text p {{ margin: 0; }}
  .ps-text-h {{ font-weight: 600; font-size: 1.05rem; color: var(--color-text); }}
  .ps-text p + p {{ margin-top: .35rem; color: var(--color-text-muted); }}
  .ps-text-link {{ display: inline-block; margin-top: .6rem; font-weight: 600; color: var(--accent-pawfolio);
    text-decoration: underline; text-underline-offset: 3px; }}
  .two {{ display: grid; gap: 2rem; }}
  @media (min-width: 880px) {{ .two {{ grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 3rem; }} }}
</style>
</head>
<body class="ps-page">
<a class="skip" href="#top">Skip to content</a>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="../" aria-label="Cleartrack Apps home">
      <span class="lockup logo-head"><img class="logo logo-on-light" src="../assets/logo.png?v=2" width="720" height="289" alt="Cleartrack Apps" decoding="async"><img class="logo logo-on-dark" src="../assets/logo-dark.png?v=2" width="720" height="289" alt="" aria-hidden="true" decoding="async"></span>
    </a>
  </div>
</header>
<main id="top">
  <section class="ps-hero">
    <div class="wrap">
      <h1>Free printable savings goal tracker</h1>
      <p class="ps-lede">Color in one box each time you set money aside, in order, and watch your goal
        fill up. Pick a $1,000 emergency fund, a $500 goal or a blank grid for anything you're saving for.</p>
      <div class="ps-actions">
        <a class="btn btn-primary btn-lg" href="#downloads">Download a free PDF</a>
      </div>
    </div>
  </section>
  <section class="ps-sec ps-alt" aria-labelledby="dl-h">
    <div class="wrap">
      <h2 class="ps-h2" id="dl-h" style="margin-inline:auto;text-align:center">Choose your tracker</h2>
      <p class="ps-sub" style="margin-inline:auto;text-align:center">Each one prints on a single sheet of US letter paper.</p>
      <figure class="chart-fig">
        <a href="emergency-fund-savings-tracker.pdf" target="_blank" rel="noopener"><img src="emergency-fund-savings-tracker-preview.png" width="935" height="1210" loading="lazy"
          alt="Emergency fund savings tracker with 100 numbered $10 boxes in ten rows and a Saved total from $100 to $1,000 at the end of each row"></a>
      </figure>
      <div class="dls" id="downloads">
{downloads()}
      </div>
      <div class="ps-text">
        <p class="ps-text-h">Rather have your phone fill in the boxes?</p>
        <p>The Bootstraps app fills in the boxes when you add an amount and shows what to set aside each
          payday. Pay once, no bank login. The printable stays free.</p>
        <a class="ps-text-link" href="{TIP_LINK}">See Bootstraps&nbsp;&rarr;</a>
      </div>
      <p class="ps-note">Free. No signup, no email.</p>
    </div>
  </section>
  <section class="ps-sec " aria-labelledby="how-h">
    <div class="wrap two">
      <div>
        <h2 class="ps-h2" id="how-h">How to use the tracker</h2>
        <ol class="ps-list">
{lis(HOW)}
        </ol>
      </div>
      <div>
        <h2 class="ps-h2" id="tips-h">Tips for reaching your goal</h2>
        <ul class="ps-list">
{lis(TIPS)}
        </ul>
      </div>
    </div>
  </section>
  <section class="ps-sec ps-alt" aria-labelledby="cta-h">
    <div class="wrap ps-cta">
      <h2 class="ps-h2" id="cta-h" style="margin-inline:auto">Want it on your phone?</h2>
      <p class="ps-sub" style="margin-inline:auto">Bootstraps is the same box grid as an app. Add an amount and
        the boxes fill in for you. It shows what to set aside each payday to finish on time and works
        offline with no bank login and no account. $4.99 once, plus VAT in the UK &amp; EU. No subscription.</p>
      <div class="ps-actions">
        <a class="btn btn-primary btn-lg" href="{APP}">See Bootstraps</a>
        <a class="btn btn-ghost btn-lg" href="{DEMO}">Try the free demo</a>
      </div>
    </div>
  </section>
  <section class="faq " aria-labelledby="faq-h">
    <div class="wrap faq-wrap">
      <h2 class="sec-title ps-h2" id="faq-h">Questions</h2>
      <div class="faq-list">
{faq_items()}
      </div>
    </div>
  </section>
</main>
<footer class="site-foot">
  <div class="wrap foot-inner">
    <div class="foot-brand">
      <div>
        <p class="foot-name">CleartrackApps</p>
        <p class="foot-note">Simple apps that work offline &mdash; no app store, no account. Granbury, Texas.</p>
      </div>
    </div>
    <nav class="foot-links" aria-label="Elsewhere">
      <a href="../savings/">Bootstraps</a>
      <a href="../pet-sitter-instructions/">Free pet sitter sheet</a>
      <a href="https://instagram.com/cleartrackapps" target="_blank" rel="noopener noreferrer">Instagram</a>
      <a href="https://www.pinterest.com/cleartrackapps" target="_blank" rel="noopener noreferrer">Pinterest</a>
      <a href="mailto:cleartrackapps@gmail.com">cleartrackapps@gmail.com</a>
    </nav>
    <p class="foot-fine">&copy; 2026 CleartrackApps.</p>
  </div>
</footer>
<script src="../app.js?v=20261014g" defer></script>
{CF_BEACON}
</body>
</html>
'''

if __name__ == "__main__":
    OUT_DIR.mkdir(exist_ok=True)
    import chrome
    PAGE = chrome.apply(PAGE, "../", "&copy; 2026 CleartrackApps.", extra="")
    (OUT_DIR / "index.html").write_text(PAGE, encoding="utf-8")
    print("wrote", OUT_DIR / "index.html")
