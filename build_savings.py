#!/usr/bin/env python3
"""Generates /savings/index.html, the Bootstraps product page.

Same shape as /budget/ (build_budget.py): hero with the real app, one price
card, three pictures, then questions. Bootstraps is a one-time $4.99 purchase
through Lemon Squeezy (plus VAT in the UK & EU). The paid app itself lives at
/bootstraps/, so this page uses /savings/.

Every feature below was checked against the Bootstraps app source
(rapunzlnflt-afk/bootstraps, v1.8.5) and its public demo. The buy link uses the
tracked /go/bootstraps/ redirect so clicks stay countable in Cloudflare.
Screenshots come from the public demo with its sample data
(assets/bootstraps-*.png), demo bar hidden. Re-run after build.py; it writes
only into ./savings/.
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "savings"
DEMO = "https://cleartrackapps.com/bootstraps-demo/"
BUY = "https://cleartrackapps.com/go/bootstraps/"
PRICE = "$4.99"

from ct_beacon import CF_BEACON

TITLE = "Bootstraps \u2014 stomp out savings goals one box at a time"
DESC = ("Turn any savings goal into a grid of boxes and stomp one each time you save. Paycheck plans, "
        "challenges and a printable grid, with no bank login and no account. $4.99 once, plus VAT in the UK & EU.")

FEATURES = [
    "Savings goals as grids of even, mixed or count-up boxes",
    "Countdown grids with one box a day until your date",
    "Picture grids: heart, star, house, tree, car or gift",
    "A per-paycheck plan to reach your target date",
    "Labels for every deposit, like Paycheck or Birthday money",
    "Take money out and the boxes un-stomp to match",
    "Split one deposit between several goals",
    "Budget tab with a sinking fund calculator, income and bills",
    "Printable grid and a tax refund checklist",
    "Save a backup file and restore it on another device",
]

FAQ = [
    ("Is this in the App Store?",
     "No. You open a link on your phone and add it to your home screen, which takes about two minutes. "
     "After that it opens from its own icon like any other app."),
    ("Do I have to link my bank?",
     "No. There's no bank login at all. When you set money aside, tap + and enter the amount, "
     "or tap a box to stomp it. You move the money yourself, in whatever account you like."),
    ("How is this different from Budget Tracker?",
     "Bootstraps' Budget tab is a quick monthly check of your income, bills and what's left for your goals; "
     "<a href=\"../budget/\">Budget Tracker</a> is the full budget, with spending by category, debt payoff and bank statement imports."),
    ("What kinds of goals can I make?",
     "Any name and any amount. Choose even boxes, mixed big and small boxes, boxes that count up "
     "($1, $2, $3\u2026), or a countdown with one box a day. You can also start from a ready-made goal like "
     "an emergency fund, the 52-Week Challenge, the 100 Envelope Challenge or a Christmas countdown."),
    ("Where is my data stored?",
     "On your phone or computer, in the browser. There's no account and no server holding your goals. "
     "Tap Save backup in Settings now and then, because clearing your browser data or removing the app "
     "also removes your goals."),
    ("Does it work offline?",
     "Yes. Entering your license key the first time needs a connection. After that, Bootstraps opens and "
     "works with no internet."),
    ("Can I use it on more than one device?",
     "Yes. One key works on up to 3 of your devices. Devices don't sync automatically, so to move your goals, "
     "tap Save backup on one and Restore on the other."),
    ("What currency does it use?",
     "Amounts show in US dollars ($). There's no currency setting."),
    ("What's the verse at the bottom?",
     "Bootstraps shows a short Bible verse about saving and stewardship each day. You can turn it off in Settings."),
    ("What happens after I buy?",
     "Your license key arrives in your receipt email. Open Bootstraps, paste the key, and the full app "
     "unlocks. There's no monthly fee and nothing else to buy."),
    ("Why is the price higher at checkout in the UK or EU?",
     "Bootstraps is $4.99, and VAT is added on top for buyers in the UK and EU, as the law there "
     "requires. Checkout shows the VAT before you pay."),
    ("What if it isn't for me?",
     "Try the free demo first. It has sample goals, so you can tap through every screen before you buy. "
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
<link rel="canonical" href="https://cleartrackapps.com/savings/">
<meta property="og:type" content="product">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="https://cleartrackapps.com/savings/">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/assets/og-bootstraps.png?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Bootstraps — savings goal app from CleartrackApps">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://cleartrackapps.com/assets/og-bootstraps.png?v=2">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../assets/favicon-180.png" sizes="180x180">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<link rel="stylesheet" href="../base.css?v=20261014g">
<link rel="stylesheet" href="../style.css?v=20261014g">
<style>
  /* Bootstraps page: same layout as /budget/. Hero with the app,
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
  .pf-ticks li::before {{ content: "\\2713"; color: var(--accent-bootstraps); font-weight: 700; margin-right: .4rem; }}
  .pf-shots {{ display: flex; gap: 1rem; justify-content: center; }}
  .pf-shot {{ flex: 1 1 0; max-width: 15rem; margin: 0; }}
  .pf-shot:nth-child(2) {{ margin-top: 2.5rem; }}
  .pf-frame {{ position: relative; border-radius: 22px; overflow: hidden; aspect-ratio: 780 / 1280;
    border: 1px solid var(--color-border); background: var(--color-surface); box-shadow: var(--shadow-md); }}
  .pf-frame img {{ width: 100%; height: auto; display: block; }}
  .pf-cap {{ margin-top: .55rem; text-align: center; font-size: var(--text-xs); color: var(--color-text-muted); }}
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
  .plan-top {{ border-top: 3px solid var(--accent-bootstraps); }}
  .plan-name {{ font-weight: 600; font-size: 1.05rem; }}
  .plan-price {{ font-family: Zodiak, Georgia, serif; font-weight: 700; font-size: 2rem; margin-top: .35rem; }}
  .plan-price small {{ font-family: var(--font-body); font-size: .9rem; font-weight: 500; color: var(--color-text-muted); margin-left: .3rem; }}
  .plan-note {{ font-size: var(--text-sm); color: var(--color-text-muted); margin-top: .2rem; }}
  .plan ul {{ margin: 1.2rem 0 1.4rem; display: grid; gap: .55rem; font-size: var(--text-sm); }}
  .plan li {{ display: grid; grid-template-columns: 1.1rem 1fr; gap: .45rem; }}
  .plan li::before {{ content: "\\2713"; color: var(--accent-bootstraps); font-weight: 700; }}
  .plan li.plus::before {{ content: "+"; }}
  .plan .btn {{ margin-top: auto; }}
  .plan-fine {{ font-size: var(--text-xs); color: var(--color-text-muted); margin-top: .8rem; }}
  .plan-fine a {{ color: var(--accent-bootstraps); font-weight: 600; }}
  /* "MedRecords MAX": the tier's name mark. */
  .pf-tag {{ display: inline-block; vertical-align: .14em; margin-left: .15em;
    font-weight: 700; font-size: .66em; letter-spacing: .04em; text-transform: uppercase; line-height: 1;
    padding: .3em .5em .26em; border-radius: 999px;
    background: var(--accent-bootstraps); color: var(--accent-bootstraps-soft); white-space: nowrap; }}

  .looks {{ list-style: none; padding: 0; margin: 2rem 0 0; display: grid; gap: 1.25rem; }}
  .look {{ display: grid; grid-template-rows: auto 1fr; background: var(--color-surface);
    border: 1px solid var(--color-border); border-radius: var(--radius-lg); overflow: hidden;
    box-shadow: var(--shadow-sm); text-decoration: none; color: inherit; height: 100%;
    transition: box-shadow .22s var(--ease), border-color .22s var(--ease); }}
  a.look:hover {{ box-shadow: var(--shadow-md); border-color: var(--accent-bootstraps); }}
  .look-img {{ aspect-ratio: 4 / 3; overflow: hidden; background: var(--color-surface-2); }}
  .look-img img {{ width: 100%; height: 100%; object-fit: cover; }}
  .look-img.top img {{ object-position: top; }}
  .look-body {{ padding: 1rem 1.1rem 1.15rem; }}
  .look-title {{ font-weight: 600; display: block; }}
  .look-title span {{ color: var(--accent-bootstraps); }}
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
    text-transform: uppercase; color: var(--accent-bootstraps); vertical-align: .1em; }}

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
    place-items: center; font-weight: 700; font-size: .8rem; background: var(--accent-bootstraps-soft); color: var(--accent-bootstraps); }}
  .bt-steps strong {{ color: var(--color-text); font-weight: 600; }}
  .price-grid {{ display: grid; gap: .5rem; }}
  @media (min-width: 62rem) {{ .price-grid {{ grid-template-columns: 1fr 1fr; gap: 3rem; align-items: start; }}
    .price-grid .plans {{ margin-top: 0; }} }}
  /* 52-Week Challenge card, right under the hero (Dec 2026). */
  .wk52-sec {{ padding: 0 0 clamp(1.5rem, 4vw, 2.5rem); }}
  .wk52 {{ display: grid; grid-template-columns: 6.5rem 1fr; gap: clamp(1rem, 3vw, 2rem);
    align-items: center; background: var(--color-surface); border: 1px solid var(--color-border);
    border-top: 3px solid var(--accent-bootstraps); border-radius: var(--radius-lg);
    padding: clamp(1rem, 3vw, 1.6rem); box-shadow: var(--shadow-sm); max-width: 52rem; }}
  .wk52-img {{ border-radius: 14px; overflow: hidden; border: 1px solid var(--color-border); background: #fff; }}
  .wk52-img img {{ width: 100%; height: auto; display: block; }}
  .wk52 h2 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; letter-spacing: -.015em;
    font-size: clamp(1.2rem, 3.4vw, 1.75rem); line-height: 1.15; }}
  @media (min-width: 46rem) {{ .wk52 {{ grid-template-columns: 10.5rem 1fr; }} }}
  .wk52 p {{ margin-top: .5rem; font-size: var(--text-sm); color: var(--color-text-muted); max-width: 46ch; }}
  .wk52 .wk52-link {{ display: inline-block; margin-top: .8rem; font-weight: 600; font-size: var(--text-sm);
    color: var(--accent-bootstraps); text-decoration: none; }}
  .wk52 .wk52-link:hover {{ text-decoration: underline; text-underline-offset: 3px; }}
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
        <p class="eyebrow">Bootstraps &mdash; for anyone saving up</p>
        <h1 id="pf-h">Turn any savings goal into boxes you stomp, one at a time.</h1>
        <p class="pf-lede">Pick a goal and Bootstraps breaks it into a grid. Each time you set money aside, you stomp boxes until the grid is full. Plan it around your paychecks, and pay once.</p>
        <div class="pf-actions">
          <a class="btn btn-primary btn-lg js-buy-cta" href="{BUY}">Buy now &mdash; {PRICE}</a>
          <a class="btn btn-ghost btn-lg js-demo-cta" href="{DEMO}">Try the free demo</a>
        </div>
        <ul class="pf-ticks">
          <li>Pay once</li>
          <li>No bank login</li>
          <li>No account</li>
          <li>Works offline</li>
          <li>Data stays on your device</li>
        </ul>
      </div>
      <div class="pf-shots">
        <figure class="pf-shot">
          <div class="pf-frame"><img src="../assets/bootstraps-goals.png?v=2" width="780" height="1600" decoding="async"
            alt="Bootstraps goals screen: $1,240 saved across 4 savings goals, an 8-week streak, 1 goal kicked (finished), and goals including a Christmas countdown and an emergency fund."></div>
          <figcaption class="pf-cap">&ldquo;Kicked&rdquo; = a goal you've finished.</figcaption>
        </figure>
        <figure class="pf-shot">
          <div class="pf-frame"><img src="../assets/bootstraps-even-grid.png" width="780" height="1600" decoding="async"
            alt="A Bootstraps emergency fund grid of even $10 boxes, with the first 30 boxes stomped and the next box partly filled."></div>
        </figure>
      </div>
    </div>
  </section>

  <section class="wk52-sec" aria-labelledby="wk52-h">
    <div class="wrap">
      <div class="wk52">
        <div class="wk52-img"><img src="../assets/bootstraps-52-week.png" width="780" height="1352" loading="lazy" decoding="async"
          alt="A Bootstraps 52-Week Challenge grid with boxes numbered 1 to 52 and the first 8 boxes stomped."></div>
        <div>
          <p class="look-tag">Starter goal</p>
          <h2 id="wk52-h">The 52&#8209;Week Challenge, ready to go</h2>
          <p>Pick it from the starter goals and all 52 boxes are set up: $1 in week 1, $2 in week 2, $1,378 by week 52. Stomp one box each week you save.</p>
          <a class="wk52-link js-demo-cta" href="https://cleartrackapps.com/bootstraps-demo/">Try it in the free demo &rarr;</a>
        </div>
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
          <li><span><strong>Paste it into Bootstraps.</strong> The full app unlocks on up to 3 of your devices.</span></li>
        </ol>
      </div>
      <div class="plans">
        <div class="plan plan-top">
          <p class="plan-name">Bootstraps</p>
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
            <span class="look-img top"><img src="../assets/bootstraps-paycheck.png?v=2" width="780" height="584" alt="Bootstraps emergency fund goal: $695 to go, estimated finish May 2027, save $63.19 per paycheck every 2 weeks to finish by May 15, 2027, next reward at 50%, with Print grid and Take money out buttons." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-title">A plan for every payday</span>
              <span class="look-copy" style="display:block">Add a target date and how often you're paid, and Bootstraps shows what to set aside each paycheck.</span>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/bootstraps-labels.png" width="780" height="584" alt="Bootstraps Add savings form with a date and label, and quick labels: Paycheck, Birthday money, Work bonus, Tax refund, Gift, Side job, Sold something and Cash back." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-title">Label where it came from</span>
              <span class="look-copy" style="display:block">Tag each deposit, like Paycheck or Birthday money, so your savings history makes sense later.</span>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/bootstraps-tax-checklist.png" width="780" height="584" alt="Bootstraps tax refund fast track checklist with steps such as Find last year's return and Collect your W-2s checked off." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-title">A tax refund checklist</span>
              <span class="look-copy" style="display:block">Fourteen steps to file early, plus a file-by date to beat last year. A guide, not tax advice.</span>
            </span>
          </div>
        </li>
      </ul>
      <p class="pf-sub" style="margin-top:1.25rem">Want to tap through it first? <a class="js-demo-cta" href="{DEMO}" style="color:var(--accent-bootstraps);font-weight:600">Try the free demo with sample data &rarr;</a></p>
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
  if (/(^|[?&])utm_medium=paid(&|$)/.test(location.search)) track('PaidLanding', {{ page: 'savings' }});
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    if (a.classList.contains('js-buy-cta')) track('CtaClick', {{ cta: 'bootstraps' }});
    else if (a.classList.contains('js-demo-cta')) track('CtaClick', {{ cta: 'bootstraps-demo' }});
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
