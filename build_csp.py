#!/usr/bin/env python3
"""Generates /cosmetic-surgery-planner/index.html, the Cosmetic Surgery Planner
product page.

Same shape as /budget/ (build_budget.py): hero with the real app, one price
card, three pictures, then questions. Cosmetic Surgery Planner is a one-time
$36.99 purchase through Lemon Squeezy (plus VAT in the UK & EU). The paid app
lives at /beauty-procedure-planner/; this page uses /cosmetic-surgery-planner/.

Every feature below was checked against the app source
(rapunzlnflt-afk/beauty-procedure-planner, v11) and its public demo
(beauty-planner-demo). The buy link uses the tracked
/go/cosmetic-surgery-planner/ redirect. The demo starts empty, so the
screenshots (assets/csp-*.png) were taken in the demo after entering a
fictional sample plan (demo banner hidden). Re-run after build.py; it writes
only into ./cosmetic-surgery-planner/.
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "cosmetic-surgery-planner"
DEMO = "https://cleartrackapps.com/beauty-planner-demo/"
BUY = "https://cleartrackapps.com/go/cosmetic-surgery-planner/"
PRICE = "$36.99"

from ct_beacon import CF_BEACON

TITLE = "Cosmetic Surgery Planner \u2014 plan the real cost and save toward it, privately"
DESC = ("Estimate the cost, compare surgeons, save toward the total and keep receipts and photos in one private "
        "planner on your phone. No account and no subscription: $36.99 once, plus VAT in the UK & EU.")

FEATURES = [
    "Cost estimator by procedure, region and surgeon rating",
    "Itemized costs, from surgeon fee to compression garments",
    "Savings plan per paycheck, with a sinking fund calculator",
    "Savings tracker with deposits and a weekly streak",
    "Printable savings grid that fills in as you save",
    "Notes, quotes and ratings for each physician",
    "Consultation questions you can add to and print",
    "Travel budget with a currency converter",
    "Medication and supplement list you can print",
    "Receipt log, document links and a before, recovery and after photo log",
]

FAQ = [
    ("Is this in the App Store?",
     "No. You open a link on your phone and add it to your home screen, which takes about two minutes. "
     "After that it opens from its own icon like any other app."),
    ("What's inside?",
     "Twelve sections: Overview, Cost Breakdown, Budget &amp; Fund, Savings Tracker, Savings Grid, Physician "
     "Selection, Consultation Questions, Travel Budget, Medication Tracker, Receipt Log, Photo Log and Document Vault."),
    ("How accurate is the cost estimator?",
     "It gives a low, average and high range from reported averages for 13 procedures in 10 regions, "
     "including the US, Mexico, Colombia, Thailand, Brazil and Turkey. It's a starting point for your budget. "
     "Always get a personal quote from your surgeon."),
    ("Where is my data stored?",
     "On your phone or computer, in the browser. There's no account and no server holding your plan, and "
     "photos you upload stay in that browser. Tap Export every week or two to save a backup file, because "
     "clearing your browser data or removing the app also removes your plan."),
    ("Does it store my documents?",
     "The Document Vault keeps links and notes, not the files themselves. Keep consent forms and other papers "
     "in your own cloud storage and paste the link in. Receipts work the same way, with an optional link to the image."),
    ("Can I use it on more than one device?",
     "Yes. One key works on up to 3 of your devices. Devices don't sync automatically, so to move your plan, "
     "tap Export on one and Import on the other."),
    ("Does it handle other currencies?",
     "Your plan is in US dollars ($). The Travel Budget lets you log trip expenses in 11 currencies and has a "
     "currency converter. Rates are approximate."),
    ("What happens after I buy?",
     "Your license key arrives in your receipt email. Open Cosmetic Surgery Planner, paste the key, and the "
     "full app unlocks. There's no monthly fee and nothing else to buy."),
    ("Why is the price higher at checkout in the UK or EU?",
     "Cosmetic Surgery Planner is $36.99, and VAT is added on top for buyers in the UK and EU, as the law "
     "there requires. Checkout shows the VAT before you pay."),
    ("What if it isn't for me?",
     "Try the free demo first. Every section works, so you can enter a plan and tap through before you buy. "
     "If you buy and change your mind, email cleartrackapps@gmail.com within 30 days for a full refund."),
]


def feature_list():
    return "\n".join(f"            <li>{t}</li>" for t in FEATURES)


def faq_items():
    return "\n".join(
        f'''      <details class="faq-item">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>''' for q, a in FAQ)


PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#f5f6f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15181e" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="https://cleartrackapps.com/cosmetic-surgery-planner/">
<meta property="og:type" content="product">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="https://cleartrackapps.com/cosmetic-surgery-planner/">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/assets/og-cosmetic-surgery-planner.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Cosmetic Surgery Planner — private procedure planner from CleartrackApps">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://cleartrackapps.com/assets/og-cosmetic-surgery-planner.png">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../assets/favicon-180.png" sizes="180x180">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<link rel="stylesheet" href="../base.css?v=20261014g">
<link rel="stylesheet" href="../style.css?v=20261014g">
<style>
  /* Cosmetic Surgery Planner page: same layout as /budget/. Hero with the app,
     one price card, three pictures, then questions. */
  .pf-hero {{ padding: clamp(2rem, 5vw, 3.5rem) 0 clamp(2.5rem, 6vw, 4rem); }}
  .pf-hero-grid {{ display: grid; gap: 2.5rem; align-items: center; }}
  .pf-hero h1 {{ font-family: Zodiak, Georgia, serif; font-weight: 700;
    font-size: clamp(1.9rem, 5vw, 3rem); letter-spacing: -.02em; max-width: 18ch; margin-top: .6rem; }}
  .pf-lede {{ max-width: 42ch; margin-top: 1rem; font-size: clamp(1rem, 2.2vw, 1.1rem);
    color: var(--color-text-muted); }}
  .pf-actions {{ display: flex; flex-wrap: wrap; gap: .8rem; margin-top: 1.8rem; }}
  .pf-watch {{ display: inline-flex; align-items: center; gap: .6rem; margin-top: 1.2rem;
    font-weight: 600; font-size: var(--text-sm); color: var(--color-text); text-decoration: none; }}
  .pf-watch:hover {{ color: var(--color-primary); }}
  .pf-play {{ width: 2rem; height: 2rem; border-radius: 50%; flex: none; position: relative;
    background: var(--btn-grad); box-shadow: var(--btn-shadow); }}
  .pf-play::after {{ content: ""; position: absolute; left: 54%; top: 50%; transform: translate(-50%, -50%);
    border-style: solid; border-width: .38rem 0 .38rem .6rem;
    border-color: transparent transparent transparent var(--color-inverse); }}
  .plan-watch {{ display: block; text-align: center; margin-top: .8rem; font-weight: 600;
    font-size: var(--text-sm); color: var(--color-primary); text-decoration: none; }}
  .plan-watch:hover {{ text-decoration: underline; text-underline-offset: 3px; }}
  .pf-ticks {{ display: flex; flex-wrap: wrap; gap: .4rem 1.1rem; margin-top: 1.4rem;
    font-size: var(--text-xs); color: var(--color-text-muted); }}
  .pf-ticks li::before {{ content: "\\2713"; color: var(--accent-beauty); font-weight: 700; margin-right: .4rem; }}
  .pf-shots {{ display: flex; gap: 1rem; justify-content: center; }}
  .pf-shot {{ flex: 1 1 0; max-width: 15rem; margin: 0; }}
  .pf-shot:nth-child(2) {{ margin-top: 2.5rem; }}
  .pf-frame {{ position: relative; border-radius: 22px; overflow: hidden; aspect-ratio: 780 / 1280;
    border: 1px solid var(--color-border); background: var(--color-surface); box-shadow: var(--shadow-md); }}
  .pf-frame img {{ width: 100%; height: auto; display: block; }}
  .pf-frame::after {{ content: ""; position: absolute; inset: auto 0 0 0; height: 16%;
    background: linear-gradient(to bottom, transparent, var(--color-surface)); pointer-events: none; }}

  .pf-sec {{ padding: clamp(2.5rem, 6vw, 4rem) 0; }}
  .pf-sec-alt {{ background: transparent; }}
  .pf-h2 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; letter-spacing: -.015em;
    font-size: clamp(1.5rem, 4vw, 2.2rem); }}
  .pf-sub {{ max-width: 52ch; margin-top: .6rem; color: var(--color-text-muted); font-size: var(--text-sm); }}

  .plans {{ display: grid; gap: 1.25rem; margin-top: 2rem; }}
  .plan {{ background: var(--color-surface); border: 1px solid var(--color-border);
    border-radius: var(--radius-lg); padding: 1.5rem 1.4rem; box-shadow: var(--shadow-sm);
    display: flex; flex-direction: column; }}
  .plan-top {{ border-top: 3px solid var(--accent-beauty); }}
  .plan-name {{ font-weight: 600; font-size: 1.05rem; }}
  .plan-price {{ font-family: Zodiak, Georgia, serif; font-weight: 700; font-size: 2rem; margin-top: .35rem; }}
  .plan-price small {{ font-family: var(--font-body); font-size: .9rem; font-weight: 500; color: var(--color-text-muted); margin-left: .3rem; }}
  .plan-note {{ font-size: var(--text-sm); color: var(--color-text-muted); margin-top: .2rem; }}
  .plan ul {{ margin: 1.2rem 0 1.4rem; display: grid; gap: .55rem; font-size: var(--text-sm); }}
  .plan li {{ display: grid; grid-template-columns: 1.1rem 1fr; gap: .45rem; }}
  .plan li::before {{ content: "\\2713"; color: var(--accent-beauty); font-weight: 700; }}
  .plan li.plus::before {{ content: "+"; }}
  .plan .btn {{ margin-top: auto; }}
  .plan-fine {{ font-size: var(--text-xs); color: var(--color-text-muted); margin-top: .8rem; }}
  .plan-fine a {{ color: var(--accent-beauty); font-weight: 600; }}
  /* "MedRecords MAX": the tier's name mark. */
  .pf-tag {{ display: inline-block; vertical-align: .14em; margin-left: .15em;
    font-weight: 700; font-size: .66em; letter-spacing: .04em; text-transform: uppercase; line-height: 1;
    padding: .3em .5em .26em; border-radius: 999px;
    background: var(--accent-beauty); color: var(--accent-beauty-soft); white-space: nowrap; }}

  .looks {{ list-style: none; padding: 0; margin: 2rem 0 0; display: grid; gap: 1.25rem; }}
  .look {{ display: grid; grid-template-rows: auto 1fr; background: var(--color-surface);
    border: 1px solid var(--color-border); border-radius: var(--radius-lg); overflow: hidden;
    box-shadow: var(--shadow-sm); text-decoration: none; color: inherit; height: 100%;
    transition: box-shadow .22s var(--ease), border-color .22s var(--ease); }}
  a.look:hover {{ box-shadow: var(--shadow-md); border-color: var(--accent-beauty); }}
  .look-img {{ aspect-ratio: 4 / 3; overflow: hidden; background: var(--color-surface-2); }}
  .look-img img {{ width: 100%; height: 100%; object-fit: cover; }}
  .look-img.top img {{ object-position: top; }}
  .look-body {{ padding: 1rem 1.1rem 1.15rem; }}
  .look-title {{ font-weight: 600; display: block; }}
  .look-title span {{ color: var(--accent-beauty); }}
  .look-copy {{ margin-top: .25rem; font-size: var(--text-sm); color: var(--color-text-muted); }}
  /* Walkthrough clip: muted, looped, plays only while on screen. */
  .clip {{ display: grid; gap: 1.5rem; align-items: center; margin-top: 1.5rem; }}
  .clip-vid {{ width: min(300px, 78vw); aspect-ratio: 9 / 16; margin: 0 auto; border-radius: var(--radius-lg);
    overflow: hidden; box-shadow: var(--shadow-md); background: #dfe7fa; }}
  .clip-vid video {{ width: 100%; height: 100%; display: block; object-fit: cover; }}
  .clip-copy ol {{ margin: .75rem 0 0; padding-left: 1.2rem; color: var(--color-text-muted); }}
  .clip-copy li {{ margin: .35rem 0; }}
  @media (min-width: 760px) {{ .clip {{ grid-template-columns: 300px 1fr; gap: 2.5rem; }} .clip-vid {{ margin: 0; }} }}
  .look-tag {{ display: block; margin-bottom: .2rem; font-size: .68rem; font-weight: 700; letter-spacing: .05em;
    text-transform: uppercase; color: var(--accent-beauty); vertical-align: .1em; }}

  .pf-faq {{ max-width: 44rem; }}
  .foot-verse {{ font-family: Zodiak, Georgia, serif; font-size: .9rem; font-style: italic;
    line-height: 1.5; color: var(--color-text-muted); }}
  .foot-verse cite {{ font-style: normal; font-size: .82em; opacity: .8; white-space: nowrap; }}

  .plans {{ max-width: 34rem; }}
  .plan ul {{ padding: 0; list-style: none; }}
  .bt-steps {{ margin: 1.5rem 0 0; padding: 0; list-style: none; counter-reset: st; display: grid; gap: .9rem;
    max-width: 30rem; font-size: var(--text-sm); color: var(--color-text-muted); }}
  .bt-steps li {{ counter-increment: st; display: grid; grid-template-columns: 1.8rem 1fr; gap: .6rem; align-items: start; }}
  .bt-steps li::before {{ content: counter(st); width: 1.8rem; height: 1.8rem; border-radius: 50%; display: grid;
    place-items: center; font-weight: 700; font-size: .8rem; background: var(--accent-beauty-soft); color: var(--accent-beauty); }}
  .bt-steps strong {{ color: var(--color-text); font-weight: 600; }}
  .price-grid {{ display: grid; gap: .5rem; }}
  @media (min-width: 62rem) {{ .price-grid {{ grid-template-columns: 1fr 1fr; gap: 3rem; align-items: start; }}
    .price-grid .plans {{ margin-top: 0; }} }}
  @media (min-width: 46rem) {{
    .looks {{ grid-template-columns: repeat(3, 1fr); }}
  }}
  @media (min-width: 62rem) {{
    .pf-hero-grid {{ grid-template-columns: 1.1fr 1fr; gap: 3rem; }}
  }}
</style>
</head>
<body>
<a class="skip" href="#top">Skip to content</a>

<header class="site-head"></header>

<main id="top">

  <section class="pf-hero" aria-labelledby="pf-h">
    <div class="wrap pf-hero-grid">
      <div>
        <p class="eyebrow">Cosmetic Surgery Planner &mdash; for planning a procedure</p>
        <h1 id="pf-h">Plan the real cost of your procedure, and save toward it privately.</h1>
        <p class="pf-lede">Estimate the cost, compare surgeons and save toward the total before you book. Twelve sections keep payments, travel, receipts and photos in one place on your phone.</p>
        <div class="pf-actions">
          <a class="btn btn-primary btn-lg js-buy-cta" href="{BUY}">Buy now &mdash; {PRICE}</a>
          <a class="btn btn-ghost btn-lg js-demo-cta" href="{DEMO}">Try the free demo</a>
        </div>
        <ul class="pf-ticks">
          <li>Pay once</li>
          <li>No account</li>
          <li>No ads</li>
          <li>Data stays on your device</li>
        </ul>
      </div>
      <div class="pf-shots">
        <figure class="pf-shot">
          <div class="pf-frame"><img src="../assets/csp-overview.png" width="780" height="1600" decoding="async"
            alt="Cosmetic Surgery Planner overview with a sample rhinoplasty goal: 15% saved, $1,400.00 of $9,500.00, $8,100.00 remaining, target September 15, 2027."></div>
        </figure>
        <figure class="pf-shot">
          <div class="pf-frame"><img src="../assets/csp-estimator.png" width="780" height="1600" decoding="async"
            alt="Procedure cost estimator for rhinoplasty in the US Southeast with a top-rated surgeon: low end $7,200, average $12,800, high end $24,000."></div>
        </figure>
      </div>
    </div>
  </section>

  <section class="pf-sec pf-sec-alt" id="price" aria-labelledby="price-h">
    <div class="wrap">
      <div class="price-grid">
      <div>
        <h2 class="pf-h2" id="price-h">One price, no subscription</h2>
        <p class="pf-sub">Buy it once and keep it. Every feature is included.</p>
        <ol class="bt-steps">
          <li><span><strong>Buy once.</strong> Secure checkout by Lemon Squeezy.</span></li>
          <li><span><strong>Get your key by email.</strong> It's in your receipt.</span></li>
          <li><span><strong>Paste it into the planner.</strong> The full app unlocks on up to 3 of your devices.</span></li>
        </ol>
      </div>
      <div class="plans">
        <div class="plan plan-top">
          <p class="plan-name">Cosmetic Surgery Planner</p>
          <p class="plan-price">{PRICE}<small>one-time</small></p>
          <p class="plan-note">Plus VAT in the UK &amp; EU. No monthly fee.</p>
          <ul>
{feature_list()}
          </ul>
          <a class="btn btn-primary btn-lg js-buy-cta" href="{BUY}">Buy now &mdash; {PRICE}</a>
          <p class="plan-fine">Your license key arrives by email. One key works on up to 3 of your devices. 30-day money-back guarantee: email <a href="mailto:cleartrackapps@gmail.com">cleartrackapps@gmail.com</a>.</p>
        </div>
      </div>
      </div>
    </div>
  </section>

  <section class="pf-sec" aria-labelledby="looks-h">
    <div class="wrap">
      <h2 class="pf-h2" id="looks-h">A closer look</h2>
      <ul class="looks">
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/csp-cost-items.png" width="780" height="584" alt="Cost Items list in a sample plan: surgeon fee $6,800.00, anesthesia $950.00 and facility fee $1,200.00." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-title">Every cost, itemized</span>
              <span class="look-copy" style="display:block">Add the surgeon fee, anesthesia, facility, travel and more, then sync the total to your goal.</span>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/csp-savings.png" width="780" height="584" alt="Savings Tracker: total saved $1,400.00, 5 deposits, average deposit $280.00, and a 5-week streak." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-title">Save week by week</span>
              <span class="look-copy" style="display:block">Record each deposit and keep your weekly streak going until the goal is met.</span>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/csp-physicians.png" width="780" height="584" alt="Your Physicians list with a sample surgeon: name, specialty, 5-star rating, location and a $150.00 consultation." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-title">Compare your surgeons</span>
              <span class="look-copy" style="display:block">Keep each surgeon's consultation cost, quote, rating and notes in one list.</span>
            </span>
          </div>
        </li>
      </ul>
      <p class="pf-sub" style="margin-top:1.25rem">Want to tap through it first? <a class="js-demo-cta" href="{DEMO}" style="color:var(--accent-beauty);font-weight:600">Try the free demo &rarr;</a></p>
    </div>
  </section>

  <section class="pf-sec pf-sec-alt" id="faq" aria-labelledby="faq-h">
    <div class="wrap pf-faq">
      <h2 class="pf-h2" id="faq-h">Questions</h2>
      <div class="faq-list" style="margin-top:1.5rem">
{faq_items()}
      </div>
    </div>
  </section>

</main>

<footer class="site-foot"></footer>

<script src="../app.js?v=20261014g" defer></script>
<script src="../meta-pixel.js" defer></script>
<script>
(function () {{
  function track(name, params) {{ if (typeof window.ctTrack === 'function') window.ctTrack(name, params || {{}}); }}
  if (/(^|[?&])utm_medium=paid(&|$)/.test(location.search)) track('PaidLanding', {{ page: 'cosmetic-surgery-planner' }});
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    if (a.classList.contains('js-buy-cta')) track('CtaClick', {{ cta: 'cosmetic-surgery-planner' }});
    else if (a.classList.contains('js-demo-cta')) track('CtaClick', {{ cta: 'cosmetic-surgery-planner-demo' }});
  }});
}})();
</script>
{CF_BEACON}
</body>
</html>
'''

OUT_DIR.mkdir(exist_ok=True)
import chrome
PAGE = chrome.apply(PAGE, "../", "&copy; 2026 CleartrackApps.")
(OUT_DIR / "index.html").write_text(PAGE, encoding="utf-8")
print(f"wrote {OUT_DIR / 'index.html'} ({len(PAGE)} bytes)")
