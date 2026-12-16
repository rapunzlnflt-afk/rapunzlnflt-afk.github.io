#!/usr/bin/env python3
"""Generates /chore-chart-for-multiple-kids/index.html: free printable weekly
chore charts for 2, 3 or 4 kids with a hand-off to Puzzle Pig. PDFs come from
make_chore_chart_printable.py. Re-run after build.py; writes only into its folder.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "chore-chart-for-multiple-kids"
URL = "https://cleartrackapps.com/chore-chart-for-multiple-kids/"
APP = "https://cleartrackapps.com/puzzle-pig-how-it-works/?src=chore-chart-page"
DEMO = "https://cleartrackapps.com/puzzle-pig-demo/?ref=chore-chart-page"
TIP_LINK = "https://cleartrackapps.com/puzzle-pig-how-it-works/?src=chore-chart-tip"

from ct_beacon import CF_BEACON

# Search wording checked 2026-12-15: Google suggests "chore chart for multiple kids
# printable" / "... free" first, plus "for 2 kids" and "for 3 kids"; Pinterest
# suggested "chore charts for multiple kids" (2026-12-09).
TITLE = "Free Printable Chore Chart for Multiple Kids (2, 3 or 4 Kids)"
DESC = ("Print a free weekly chore chart for multiple kids: a section for each child, what each chore pays "
        "and a box for every day. Versions for 2, 3 or 4 kids. PDF, no signup.")

PRICE_LINE = ("$19.99 one-time, plus VAT in the UK &amp; EU. One key works on up to 5 devices. "
              "30-day money-back guarantee.")

DOWNLOADS = [
    ("chore-chart-2-kids.pdf", "2 kids", "Two sections with 7 chore rows each."),
    ("chore-chart-3-kids.pdf", "3 kids", "Three sections with 5 chore rows each."),
    ("chore-chart-4-kids.pdf", "4 kids", "Four sections with 3 chore rows each."),
    ("chore-chart-example.pdf", "Filled-in example", "A sample week for Sophie, Leo and Maya, to show how it works."),
]

HOW = [
    ("Write each child's name in their own section.",
     "Each section has its own color, so everyone can find their row from across the kitchen."),
    ("List their chores and what each one pays.",
     "Leave Pays blank if you don't pay for chores. The chart works either way."),
    ("Check a box each day the chore is done.",
     "Sun through Sat, one box per day. Skip the days a chore doesn't happen."),
    ("Add it up on Saturday.",
     "Count the checks in each row, times what the chore pays, and write the total in Earned this week."),
    ("Print a fresh sheet each week.",
     "Write the date at the top so you can look back at past weeks."),
]

TIPS = [
    ("Match chores to age, not just the list.",
     "A 5-year-old can feed the dog or make the bed. Older kids can take the trash out or load the dishwasher."),
    ("Give everyone a few of the same chores.",
     "Shared chores like Make bed feel fair, and each child's extras can fit their age."),
    ("Rotate the chores nobody wants.",
     "Swap the least-liked job each week so it doesn't always land on the same child."),
    ("Keep it to three to five chores each.",
     "A short list they can finish beats a long one they give up on."),
    ("Pay on the same day every week.",
     "Kids stay motivated when they know Saturday is when the checks turn into money."),
]

FAQ = [
    ("Is this chore chart really free?",
     "Yes. No signup and no email. Download it, print it, and put it on the fridge."),
    ("Which one should I print?",
     "Pick the one for the number of kids you have: 2, 3 or 4. Each child gets their own section on the same page. "
     "For more than four kids, print two sheets."),
    ("Do I have to pay for chores?",
     "No. The Pays column is optional. Leave it blank and use the chart just to track who did what."),
    ("How do I work out what each child earned?",
     "For each chore, count the checked boxes and multiply by what it pays. Add the rows together and write it in "
     "Earned this week. In the example, Sophie made her bed 6 days at $0.50, which is $3.00."),
    ("What size does it print?",
     "Portrait, on US letter paper. It also fits on A4 if you choose Fit to page when printing."),
    ("Is there an app that does this for more than one kid?",
     "Puzzle Pig is the chore and allowance app we make. Each child taps \u201cI Did It!\u201d on their own phone "
     "and you approve it on yours. Earnings go into Save, Spend and Give jars, and kids can save toward a goal. "
     "Kids without a phone can use their own screen on yours. It's $19.99 one-time, plus VAT in the UK &amp; EU. "
     "One key works on up to 5 devices, and each child's phone counts as one. You can try the free demo first. "
     "This printable stays free."),
]


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")


FAQ_LD = json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                   for q, a in FAQ]}, ensure_ascii=False)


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
<meta name="theme-color" content="#fbf6ee" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#171a14" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="Free printable chore chart for multiple kids">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/chore-chart-for-multiple-kids/chore-chart-example-preview.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../assets/favicon-180.png" sizes="180x180">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<link rel="stylesheet" href="../base.css?v=20261014g">
<link rel="stylesheet" href="../style.css?v=20261014g">
<script type="application/ld+json">{FAQ_LD}</script>
<style>
  /* Puzzle Pig Garden Patch: cream, sage and rose. */
  body.cc-page {{
    --color-bg: #fbf6ee; --color-bg-alt: #f2ede1; --color-surface: #ffffff; --color-surface-2: #fbf9f4;
    --color-border: #e6e0d4; --color-border-strong: #d6cfbf; --color-text: #33402a; --color-text-muted: #5f6656;
    --color-primary: #4f6839; --color-primary-hover: #435a30; --color-focus: #4f6839;
    --cc-accent: #4f6839; --cc-soft: #eaf1e1; --cc-rose: #b8505e;
    background-color: var(--color-bg);
  }}
  [data-theme='dark'] body.cc-page {{
    --color-bg: #171a14; --color-bg-alt: #1d2119; --color-surface: #22271d; --color-surface-2: #282e22;
    --color-border: #363d2f; --color-border-strong: #454d3c; --color-text: #e2e6dc; --color-text-muted: #a4ab9a;
    --color-primary: #a9c98b; --color-primary-hover: #bcd8a1; --color-focus: #a9c98b;
    --cc-accent: #a9c98b; --cc-soft: #263021; --cc-rose: #e39aa4;
  }}
  @media (prefers-color-scheme: dark) {{
    :root:not([data-theme='light']) body.cc-page {{
      --color-bg: #171a14; --color-bg-alt: #1d2119; --color-surface: #22271d; --color-surface-2: #282e22;
      --color-border: #363d2f; --color-border-strong: #454d3c; --color-text: #e2e6dc; --color-text-muted: #a4ab9a;
      --color-primary: #a9c98b; --color-primary-hover: #bcd8a1; --color-focus: #a9c98b;
      --cc-accent: #a9c98b; --cc-soft: #263021; --cc-rose: #e39aa4;
    }}
  }}
  body.cc-page .btn-primary {{ color: #fff; }}
  [data-theme='dark'] body.cc-page .btn-primary {{ color: #1a2214; }}
  @media (prefers-color-scheme: dark) {{ :root:not([data-theme='light']) body.cc-page .btn-primary {{ color: #1a2214; }} }}
  body.cc-page .site-head {{ background: color-mix(in srgb, var(--color-bg) 92%, transparent); }}
  body.cc-page .cc-alt, body.cc-page .faq {{ background: color-mix(in srgb, var(--color-bg-alt) 60%, transparent); }}
  .cc-hero {{ padding: clamp(1.5rem, 4vw, 2.5rem) 0 1rem; text-align: center; }}
  .cc-hero h1 {{ font-family: Zodiak, Georgia, serif; font-weight: 700;
    font-size: clamp(1.85rem, 5.4vw, 3rem); letter-spacing: -.02em; max-width: 20ch; margin: .4rem auto 0; }}
  .cc-lede {{ max-width: 48ch; margin: .9rem auto 0; font-size: clamp(1rem, 2.2vw, 1.1rem); color: var(--color-text-muted); }}
  .cc-sec {{ padding: clamp(2rem, 5vw, 3.5rem) 0; }}
  .cc-h2 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; letter-spacing: -.015em;
    font-size: clamp(1.5rem, 4vw, 2.2rem); max-width: 26ch; }}
  .cc-sub {{ max-width: 52ch; margin-top: .6rem; color: var(--color-text-muted); }}
  .cc-center {{ margin-inline: auto; text-align: center; }}
  .cc-actions {{ display: flex; flex-wrap: wrap; gap: .7rem; justify-content: center; margin-top: 1.4rem; }}
  .cc-note {{ margin-top: .8rem; font-size: .9rem; color: var(--color-text-muted); text-align: center; }}
  .cc-list {{ max-width: 58ch; margin: 1.2rem 0 0; padding-left: 1.2rem; display: grid; gap: .7rem; }}
  ol.cc-list {{ padding-left: 1.4rem; }}
  .chart-fig {{ max-width: 34rem; margin: 1.4rem auto 0; }}
  .chart-fig a {{ display: block; }}
  .chart-fig img {{ width: 100%; height: auto; display: block; background: #fff;
    border: 1px solid var(--color-border); border-radius: 6px; box-shadow: 0 6px 24px rgba(0,0,0,.08); }}
  .chart-fig figcaption {{ margin-top: .6rem; font-size: .85rem; color: var(--color-text-muted); text-align: center; }}
  .dls {{ display: grid; gap: .8rem; max-width: 60rem; margin: 1.6rem auto 0; grid-template-columns: 1fr; }}
  @media (min-width: 560px) {{ .dls {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
  @media (min-width: 900px) {{ .dls {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }} }}
  .dl {{ display: flex; flex-direction: column; gap: .3rem; padding: 1rem 1.1rem; text-decoration: none;
    color: var(--color-text); background: var(--color-surface); border: 1px solid var(--color-border);
    border-radius: var(--radius-lg, 12px); transition: border-color .15s, transform .15s; }}
  .dl:hover {{ border-color: var(--cc-accent); transform: translateY(-1px); }}
  .dl:focus-visible {{ outline: 2px solid var(--cc-accent); outline-offset: 2px; }}
  .dl-k {{ font-weight: 600; font-size: 1.05rem; }}
  .dl-d {{ font-size: .92rem; color: var(--color-text-muted); }}
  .dl-go {{ margin-top: auto; padding-top: .3rem; font-weight: 600; color: var(--cc-accent); }}
  .cc-text {{ max-width: 60rem; margin: 1.4rem auto 0; padding: 1rem 1.1rem; border-radius: var(--radius, 8px);
    background: var(--cc-soft); border: 1px solid color-mix(in srgb, var(--cc-accent) 25%, transparent); }}
  .cc-text p {{ margin: 0; }}
  .cc-text-h {{ font-weight: 600; font-size: 1.05rem; color: var(--color-text); }}
  .cc-text p + p {{ margin-top: .35rem; color: var(--color-text-muted); }}
  .cc-text-link {{ display: inline-block; margin-top: .6rem; font-weight: 600; color: var(--cc-accent);
    text-decoration: underline; text-underline-offset: 3px; }}
  .two {{ display: grid; gap: 2rem; }}
  @media (min-width: 880px) {{ .two {{ grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 3rem; }} }}
  /* Puzzle Pig hand-off with real app screens */
  .pp {{ max-width: 60rem; margin: 0 auto; }}
  .pp-head {{ text-align: center; }}
  .pp-shots {{ display: grid; gap: 1rem; margin: 1.6rem auto 0; grid-template-columns: 1fr; max-width: 60rem; }}
  @media (min-width: 720px) {{ .pp-shots {{ grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: start; }} }}
  .pp-shot {{ margin: 0; background: var(--color-surface); border: 1px solid var(--color-border);
    border-radius: 18px; padding: .75rem; }}
  .pp-shot img {{ width: 100%; height: auto; display: block; border-radius: 12px; border: 1px solid var(--color-border);
    max-height: 26rem; object-fit: cover; object-position: top; }}
  .pp-shot figcaption {{ margin-top: .65rem; font-size: .95rem; color: var(--color-text-muted); }}
  .pp-shot figcaption strong {{ display: block; color: var(--color-text); font-size: 1rem; margin-bottom: .15rem; }}
  .pp-step {{ display: inline-grid; place-items: center; width: 1.6rem; height: 1.6rem; border-radius: 50%;
    background: var(--cc-accent); color: var(--color-bg); font-weight: 700; font-size: .85rem; margin-right: .4rem; }}
  .pp-buy {{ text-align: center; margin-top: 1.6rem; }}
  .pp-price {{ max-width: 40rem; margin: .9rem auto 0; font-size: .95rem; color: var(--color-text-muted); }}
  .pp-price a {{ color: var(--cc-accent); }}
</style>
</head>
<body class="cc-page">
<a class="skip" href="#top">Skip to content</a>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="../" aria-label="Cleartrack Apps home">
      <span class="lockup logo-head"><img class="logo logo-on-light" src="../assets/logo.png?v=2" width="720" height="289" alt="Cleartrack Apps" decoding="async"><img class="logo logo-on-dark" src="../assets/logo-dark.png?v=2" width="720" height="289" alt="" aria-hidden="true" decoding="async"></span>
    </a>
  </div>
</header>
<main id="top">
  <section class="cc-hero">
    <div class="wrap">
      <h1>Free printable chore chart for multiple kids</h1>
      <p class="cc-lede">One page for the whole family. Each child gets their own section with their chores,
        what each one pays and a box for every day of the week. Print it for 2, 3 or 4 kids.</p>
      <div class="cc-actions">
        <a class="btn btn-primary btn-lg" href="#downloads">Download a free PDF</a>
      </div>
    </div>
  </section>
  <section class="cc-sec cc-alt" aria-labelledby="dl-h">
    <div class="wrap">
      <h2 class="cc-h2 cc-center" id="dl-h">Choose your chart</h2>
      <p class="cc-sub cc-center">Each one prints on a single sheet of US letter paper. Here's a sample week for three kids.</p>
      <figure class="chart-fig">
        <a href="chore-chart-example.pdf" target="_blank" rel="noopener"><img src="chore-chart-example-preview.png" width="935" height="1210" loading="lazy"
          alt="Weekly chore chart for three kids, filled in for Sophie, Leo and Maya, with chores, what each pays, check marks for Sunday to Saturday and each child's total earned"></a>
        <figcaption>Sample names. The blank charts have a Name line for each child.</figcaption>
      </figure>
      <div class="dls" id="downloads">
{downloads()}
      </div>
      <div class="cc-text">
        <p class="cc-text-h">Rather skip the Saturday math?</p>
        <p>In the Puzzle Pig app, each child taps &ldquo;I Did It!&rdquo; and you approve it on your phone.
          It adds up what each child earned for you. The printable stays free.</p>
        <a class="cc-text-link" href="{TIP_LINK}">See how Puzzle Pig works&nbsp;&rarr;</a>
      </div>
      <p class="cc-note">Free. No signup, no email.</p>
    </div>
  </section>
  <section class="cc-sec" aria-labelledby="how-h">
    <div class="wrap two">
      <div>
        <h2 class="cc-h2" id="how-h">How to use the chart</h2>
        <ol class="cc-list">
{lis(HOW)}
        </ol>
      </div>
      <div>
        <h2 class="cc-h2" id="tips-h">Tips for chores with more than one kid</h2>
        <ul class="cc-list">
{lis(TIPS)}
        </ul>
      </div>
    </div>
  </section>
  <section class="cc-sec cc-alt" aria-labelledby="pp-h">
    <div class="wrap pp">
      <div class="pp-head">
        <h2 class="cc-h2 cc-center" id="pp-h">The same chart, on your phones</h2>
        <p class="cc-sub cc-center">Puzzle Pig is a chore and allowance app for families. Add each child, give
          them their own chores, and approve what they finish. Earnings go into Save, Spend and Give jars.</p>
      </div>
      <div class="pp-shots">
        <figure class="pp-shot">
          <img src="puzzle-pig-three-kids.jpg" width="780" height="1935" loading="lazy"
            alt="Puzzle Pig Parent Settings with three children, Sophie, Leo and Maya, and six chores showing which child each one is assigned to">
          <figcaption><strong><span class="pp-step">1</span>Every kid, one list</strong>Add each child and tap their initial to give them a chore.</figcaption>
        </figure>
        <figure class="pp-shot">
          <img src="puzzle-pig-kid-waiting.jpg" width="702" height="1519" loading="lazy"
            alt="Sophie's Puzzle Pig screen with Save, Spend and Give jars and Today's Chores, where Make bed and Homework show Waiting">
          <figcaption><strong><span class="pp-step">2</span>Kids tap &ldquo;I Did It!&rdquo;</strong>On their own phone, or their own screen on yours.</figcaption>
        </figure>
        <figure class="pp-shot">
          <img src="puzzle-pig-parent-approve.jpg" width="702" height="1519" loading="lazy"
            alt="Puzzle Pig parent screen with Sophie's Homework and Make bed waiting, each with Approve and Reject buttons">
          <figcaption><strong><span class="pp-step">3</span>You approve it</strong>The money goes into their jars. Your Parent PIN keeps approvals yours.</figcaption>
        </figure>
      </div>
      <p class="cc-note">Screens from the Puzzle Pig demo with a sample family.</p>
      <div class="pp-buy">
        <div class="cc-actions">
          <a class="btn btn-primary btn-lg" href="{APP}">See how Puzzle Pig works</a>
          <a class="btn btn-ghost btn-lg" href="{DEMO}">Try the free demo</a>
        </div>
        <p class="pp-price">{PRICE_LINE}</p>
      </div>
    </div>
  </section>
  <section class="faq" aria-labelledby="faq-h">
    <div class="wrap faq-wrap">
      <h2 class="sec-title cc-h2" id="faq-h">Questions</h2>
      <div class="faq-list">
{faq_items()}
      </div>
    </div>
  </section>
</main>
<footer class="site-foot">
  <div class="wrap foot-inner">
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
