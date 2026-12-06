#!/usr/bin/env python3
"""Generates /budget-from-bank-statement/index.html: a free guide to budgeting
from a downloaded bank statement, without linking a bank account.

Written for searches like "how to budget from a bank statement" and "budget
without linking bank account" (the "budget app no subscription" results are
all comparison lists). It has a fillable one-month worksheet whose numbers
stay only in this browser's local storage, then leads to /budget/ and the
Budget Tracker demo.

Budget Tracker claims are limited to what the app does: $29.99 once (plus VAT
in the UK & EU), CSV or OFX import with a preview, no bank login. Same look
as /budget/ (build_budget.py). Re-run after build.py; it writes only into
./budget-from-bank-statement/.
"""
import json
import pathlib

from ct_beacon import CF_BEACON

ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "budget-from-bank-statement"
URL = "https://cleartrackapps.com/budget-from-bank-statement/"
PRODUCT = "../budget/"
DEMO = "https://cleartrackapps.com/budget-tracker-demo/"

TITLE = "How to Budget From Your Bank Statement (No Bank Login)"
DESC = ("Turn one downloaded bank statement into a monthly budget, step by step. "
        "Free worksheet, no signup, and no bank login.")

# (id, label, hint)
CATEGORIES = [
    ("housing", "Housing", "Rent or mortgage"),
    ("utilities", "Utilities and phone", "Power, water, internet, phone"),
    ("groceries", "Groceries", ""),
    ("eating", "Eating out", "Restaurants, takeout, coffee"),
    ("transport", "Transportation", "Gas, transit, car payment"),
    ("insurance", "Insurance", "Car, health, home or renters"),
    ("debt", "Debt payments", "Cards and loans, beyond the bill itself"),
    ("subs", "Subscriptions", "Streaming, apps, memberships"),
    ("shopping", "Shopping", "Clothes, household, online orders"),
    ("health", "Health", "Doctor, pharmacy"),
    ("family", "Kids and pets", ""),
    ("giving", "Gifts and giving", ""),
    ("savings", "Savings", "Money you moved to savings"),
    ("other", "Everything else", ""),
]

STEPS = [
    ("Download last month's transactions",
     "Sign in to your bank's own website or app, open the account, and look for <strong>Download</strong> or "
     "<strong>Export</strong> next to your transactions. Choose <strong>CSV</strong> if it's offered. "
     "<strong>OFX</strong> or <strong>QFX</strong> (sometimes labeled Quicken or Web Connect) works too. "
     "Pick the last full month, and do the same for each credit card you use."),
    ("Skip the PDF if you can",
     "The PDF statement is made for reading, not sorting. A CSV opens in any spreadsheet, one transaction per row. "
     "If your bank only gives you a PDF, you can still read it and add up each category by hand."),
    ("Take out what isn't spending",
     "Cross off transfers between your own accounts and the payment from checking to your credit card. "
     "That money is already counted in the card's purchases, so counting it again makes the month look worse than it was."),
    ("Sort every row into a few categories",
     "Ten to fifteen categories is plenty. Rent, groceries, eating out, gas, subscriptions: use the worksheet below "
     "as a starting list. Add a column in your spreadsheet for the category, then sort by it."),
    ("Total each category, and look for surprises",
     "Write each total in the worksheet's &ldquo;Last month&rdquo; column. Most people find one or two things here: "
     "a subscription they forgot, or more eating out than they guessed."),
    ("Plan next month",
     "In the &ldquo;Next month&rdquo; column, start with income, then bills you can't change, then savings and debt. "
     "What's left is your spending money. When the next statement comes, do it again and compare."),
]

FAQ = [
    ("Can I budget without linking my bank account?",
     "Yes. Download your transactions from your bank's own website as a CSV or OFX file, sort them into "
     "categories, and plan next month from the totals. You never give your bank login to anyone else. "
     "The trade-off is that nothing updates on its own, so you download a new file each week or month."),
    ("What's the difference between CSV, OFX and QFX?",
     "A CSV is a plain table that opens in Excel, Google Sheets or Numbers. OFX and QFX are formats made for "
     "money apps, and QFX is Quicken's version of OFX. Any of them works for a budget. Choose CSV if you're "
     "using a spreadsheet."),
    ("Can I make a budget from a PDF bank statement?",
     "Yes, by reading it and adding up each category yourself. Most budget apps, including Budget Tracker, "
     "import CSV or OFX files rather than PDFs, so download one of those if your bank offers it."),
    ("How often should I do this?",
     "Once a month works for most people. If money is tight before payday, download every week and check "
     "what's left in each category."),
    ("Is the worksheet free?",
     "Yes. No signup and no email. Your numbers are saved only in this browser on this device, and "
     "nothing is sent anywhere."),
    ("Is there an app that reads the statement for me?",
     "Budget Tracker is the app we make for this. You choose the CSV or OFX file from your bank, check the "
     "rows, and import them. It never asks for your bank login. It's $29.99 once, plus VAT in the UK and EU, "
     "and the free demo has a sample statement you can try."),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def steps_html():
    return "\n".join(
        f'''        <li><span><strong class="st-h">{t}</strong> {d}</span></li>''' for t, d in STEPS)


def rows_html():
    out = []
    for k, label, hint in CATEGORIES:
        h = f'<span class="ws-hint">{esc(hint)}</span>' if hint else ""
        out.append(
            f'''            <tr><th scope="row">{esc(label)}{h}</th>'''
            f'''<td><input class="ws-in" inputmode="decimal" data-k="{k}-last" aria-label="{esc(label)}, last month" placeholder="0"></td>'''
            f'''<td><input class="ws-in" inputmode="decimal" data-k="{k}-next" aria-label="{esc(label)}, next month" placeholder="0"></td></tr>''')
    return "\n".join(out)


def faq_html():
    return "\n".join(
        f'''      <details class="faq-item">
        <summary>{esc(q)}</summary>
        <p>{esc(a)}</p>
      </details>''' for q, a in FAQ)


FAQ_LD = json.dumps({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
}, ensure_ascii=False)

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
<meta property="og:type" content="article">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="How to budget from your bank statement, with no bank login">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/assets/og-budget-tracker.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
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
  /* Same look as /budget/: Zodiak headings, white cards, cocoa Budget Tracker accent. */
  .pf-hero {{ padding: clamp(2rem, 5vw, 3.5rem) 0 clamp(1.5rem, 4vw, 2.5rem); }}
  .pf-hero h1 {{ font-family: Zodiak, Georgia, serif; font-weight: 700;
    font-size: clamp(1.9rem, 5vw, 3rem); letter-spacing: -.02em; max-width: 20ch; margin-top: .6rem; line-height: 1.1; }}
  .pf-lede {{ max-width: 50ch; margin-top: 1rem; font-size: clamp(1rem, 2.2vw, 1.1rem); color: var(--color-text-muted); }}
  .pf-ticks {{ display: flex; flex-wrap: wrap; gap: .4rem 1.1rem; margin-top: 1.4rem; padding: 0; list-style: none;
    font-size: var(--text-xs); color: var(--color-text-muted); }}
  .pf-ticks li::before {{ content: "\\2713"; color: var(--accent-budget); font-weight: 700; margin-right: .4rem; }}
  .pf-jump {{ display: inline-block; margin-top: 1.4rem; font-weight: 600; font-size: var(--text-sm);
    color: var(--accent-budget); text-decoration: underline; text-underline-offset: 3px; }}

  .pf-sec {{ padding: clamp(2rem, 5vw, 3.5rem) 0; }}
  .pf-h2 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; letter-spacing: -.015em;
    font-size: clamp(1.5rem, 4vw, 2.2rem); max-width: 26ch; line-height: 1.15; }}
  .pf-sub {{ max-width: 56ch; margin-top: .6rem; color: var(--color-text-muted); }}
  .pf-narrow {{ max-width: 46rem; }}

  .why {{ display: grid; gap: 1rem; margin-top: 1.5rem; }}
  @media (min-width: 46rem) {{ .why {{ grid-template-columns: 1fr 1fr; }} }}
  .why-card {{ background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-lg);
    padding: 1.2rem 1.3rem; box-shadow: var(--shadow-sm); }}
  .why-card h3 {{ font-family: inherit; font-weight: 600; font-size: 1.02rem; margin: 0; }}
  .why-card ul {{ margin: .7rem 0 0; padding: 0; list-style: none; display: grid; gap: .5rem;
    font-size: var(--text-sm); color: var(--color-text-muted); }}
  .why-card li {{ display: grid; grid-template-columns: 1.1rem 1fr; gap: .45rem; }}
  .why-card li::before {{ content: "\\2713"; color: var(--accent-budget); font-weight: 700; }}
  .why-card.minus li::before {{ content: "\\2013"; }}

  .bt-steps {{ margin: 1.6rem 0 0; padding: 0; list-style: none; counter-reset: st; display: grid; gap: 1.15rem;
    color: var(--color-text-muted); }}
  .bt-steps li {{ counter-increment: st; display: grid; grid-template-columns: 2rem 1fr; gap: .8rem; align-items: start; }}
  .bt-steps li::before {{ content: counter(st); width: 2rem; height: 2rem; border-radius: 50%; display: grid;
    place-items: center; font-weight: 700; font-size: .85rem; background: var(--accent-budget-soft); color: var(--accent-budget); }}
  .bt-steps .st-h {{ display: block; color: var(--color-text); font-weight: 600; font-size: 1.02rem; margin-bottom: .2rem; }}
  .bt-steps strong {{ color: var(--color-text); font-weight: 600; }}

  /* Worksheet */
  .sheet {{ max-width: 46rem; margin-top: 1.5rem; background: var(--color-surface); border: 1px solid var(--color-border);
    border-top: 3px solid var(--accent-budget); border-radius: var(--radius-lg); padding: clamp(1rem, 4vw, 1.8rem);
    box-shadow: var(--shadow-sm); }}
  .sheet-title {{ font-family: Zodiak, Georgia, serif; font-weight: 700; font-size: 1.35rem; margin: 0; }}
  .sheet-month {{ display: flex; align-items: center; gap: .6rem; margin-top: .6rem; font-size: var(--text-sm);
    color: var(--color-text-muted); }}
  .sheet-month input {{ font: inherit; color: var(--color-text); background: var(--color-surface-2);
    border: 1px solid var(--color-border); border-radius: 8px; padding: .35rem .55rem; width: 11rem; }}
  .ws {{ width: 100%; border-collapse: collapse; margin-top: 1rem; font-size: var(--text-sm); }}
  .ws th, .ws td {{ padding: .4rem .3rem; text-align: left; vertical-align: middle; }}
  .ws thead th {{ font-size: .72rem; font-weight: 700; letter-spacing: .05em; text-transform: uppercase;
    color: var(--accent-budget); border-bottom: 2px solid var(--accent-budget); }}
  .ws thead th:not(:first-child), .ws td {{ width: 7.5rem; text-align: right; }}
  .ws tbody tr + tr th, .ws tbody tr + tr td {{ border-top: 1px solid var(--color-border); }}
  .ws tbody th {{ font-weight: 500; color: var(--color-text); }}
  .ws-hint {{ display: block; font-size: .78rem; font-weight: 400; color: var(--color-text-muted); }}
  .ws-group th {{ padding-top: 1rem; font-size: .72rem; font-weight: 700; letter-spacing: .05em; text-transform: uppercase;
    color: var(--color-text-muted); border-top: 0 !important; }}
  @media (max-width: 30rem) {{ .ws thead th:not(:first-child), .ws td {{ width: 5.4rem; }} .ws th, .ws td {{ padding: .4rem .15rem; }} }}
  .ws-in {{ width: 100%; max-width: 7rem; font: inherit; text-align: right; color: var(--color-text);
    background: var(--color-surface-2); border: 1px solid var(--color-border); border-radius: 8px; padding: .4rem .5rem; }}
  .ws-in:focus {{ outline: 2px solid var(--accent-budget); outline-offset: 1px; border-color: transparent; }}
  .ws tfoot th, .ws tfoot td {{ border-top: 1px solid var(--color-border-strong); padding-top: .6rem; font-weight: 600; }}
  .ws tfoot tr.left th, .ws tfoot tr.left td {{ font-size: 1rem; }}
  .ws .neg {{ color: #a2463e; }}
  [data-theme='dark'] .ws .neg {{ color: #e59a92; }}
  .sheet-tools {{ display: flex; flex-wrap: wrap; align-items: center; gap: .6rem 1.4rem; margin-top: 1.3rem; }}
  .linkbtn {{ background: none; border: 0; padding: .4rem 0; font: inherit; font-weight: 600; color: var(--accent-budget);
    cursor: pointer; text-decoration: underline; text-underline-offset: 3px; }}
  .sheet-note {{ margin: .9rem 0 0; font-size: .85rem; color: var(--color-text-muted); }}
  .print-only {{ display: none; }}

  /* Budget Tracker hand-off */
  .bt-card {{ display: grid; gap: 1.5rem; align-items: center; margin-top: 1.6rem; background: var(--color-surface);
    border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: clamp(1.1rem, 4vw, 1.8rem); box-shadow: var(--shadow-sm); }}
  @media (min-width: 52rem) {{ .bt-card {{ grid-template-columns: 1fr 1.1fr; gap: 2.2rem; }} }}
  .bt-img {{ border-radius: var(--radius-md, 12px); overflow: hidden; border: 1px solid var(--color-border); background: var(--color-surface-2); }}
  .bt-img img {{ width: 100%; height: auto; display: block; }}
  .bt-tag {{ display: inline-block; font-size: .7rem; font-weight: 700; letter-spacing: .05em; text-transform: uppercase;
    padding: .28em .6em; border-radius: 999px; background: var(--accent-budget-soft); color: var(--accent-budget); }}
  .bt-card h3 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; font-size: 1.4rem; margin: .5rem 0 0; }}
  .bt-card p {{ margin: .5rem 0 0; color: var(--color-text-muted); font-size: var(--text-sm); }}
  .bt-card ul {{ margin: .9rem 0 0; padding: 0; list-style: none; display: grid; gap: .45rem; font-size: var(--text-sm); }}
  .bt-card li {{ display: grid; grid-template-columns: 1.1rem 1fr; gap: .45rem; }}
  .bt-card li::before {{ content: "\\2713"; color: var(--accent-budget); font-weight: 700; }}
  .bt-actions {{ display: flex; flex-wrap: wrap; gap: .7rem; margin-top: 1.3rem; }}
  .bt-fine {{ margin-top: .8rem; font-size: var(--text-xs); color: var(--color-text-muted); }}
  .pf-faq {{ max-width: 44rem; }}

  @media print {{
    @page {{ margin: 12mm; }}
    body {{ background: #fff !important; color: #000 !important; }}
    .site-head, .site-foot, .skip, .no-print, .sheet-tools, .sheet-note {{ display: none !important; }}
    .pf-sec {{ padding: 0 !important; }}
    .sheet {{ border: 0; box-shadow: none; padding: 0; margin: 0; max-width: none; font-size: 9.5pt; }}
    .print-only {{ display: block; font-size: 8.5pt; color: #333; margin: .2rem 0 0; }}
    .ws-in {{ border: 0; border-bottom: 1px solid #999; border-radius: 0; background: #fff; color: #000; }}
    .ws th, .ws td {{ padding: .18rem .3rem; }}
    .ws thead th {{ color: #000; border-color: #555; }}
    .ws-hint {{ display: none; }}
    .ws-in::placeholder, .sheet-month input::placeholder {{ color: transparent; }}
  }}
</style>
</head>
<body>
<a class="skip" href="#top">Skip to content</a>

<header class="site-head"></header>

<main id="top">

  <section class="pf-hero no-print" aria-labelledby="pf-h">
    <div class="wrap">
      <p class="eyebrow">Free guide &mdash; budgeting without a bank login</p>
      <h1 id="pf-h">How to budget from your bank statement</h1>
      <p class="pf-lede">You don't have to connect a budget app to your bank. Download last month's transactions, sort them into a few categories, and you have a budget. It takes about an hour the first time and less after that.</p>
      <ul class="pf-ticks">
        <li>No bank login</li>
        <li>Free worksheet</li>
        <li>No signup</li>
        <li>Works with any bank that offers a download</li>
      </ul>
      <a class="pf-jump" href="#worksheet">Skip to the worksheet &darr;</a>
    </div>
  </section>

  <section class="pf-sec no-print" aria-labelledby="why-h" style="padding-top:0">
    <div class="wrap">
      <h2 class="pf-h2" id="why-h">Why budget from a statement?</h2>
      <p class="pf-sub">Budget apps that link to your bank usually connect through a separate data company. Plenty of people would rather not set that up. A downloaded statement gets you the same transactions on your own terms.</p>
      <div class="why">
        <div class="why-card">
          <h3>What you get</h3>
          <ul>
            <li>Your bank password stays with your bank.</li>
            <li>No connection to break, refresh or turn off later.</li>
            <li>You choose which accounts and months go in.</li>
            <li>Every transaction, without typing them in one by one.</li>
          </ul>
        </div>
        <div class="why-card minus">
          <h3>What you give up</h3>
          <ul>
            <li>Nothing updates by itself. You download a new file each week or month.</li>
            <li>Cash spending still has to be written down.</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="pf-sec no-print" aria-labelledby="steps-h" style="padding-top:0">
    <div class="wrap pf-narrow">
      <h2 class="pf-h2" id="steps-h">Six steps from statement to budget</h2>
      <ol class="bt-steps">
{steps_html()}
      </ol>
    </div>
  </section>

  <section class="pf-sec" id="worksheet" aria-labelledby="ws-h" style="padding-top:0">
    <div class="wrap">
      <h2 class="pf-h2 no-print" id="ws-h">Free one-month worksheet</h2>
      <p class="pf-sub no-print">Fill in last month from your statement, then plan next month beside it. Totals add up as you type.</p>
      <form class="sheet" id="sheet" onsubmit="return false">
        <p class="sheet-title">Budget from my bank statement</p>
        <p class="print-only">Free worksheet from cleartrackapps.com/budget-from-bank-statement</p>
        <label class="sheet-month">Statement month <input type="text" data-k="month" placeholder="e.g. December 2026"></label>
        <table class="ws">
          <thead>
            <tr><th scope="col">Category</th><th scope="col">Last month</th><th scope="col">Next month</th></tr>
          </thead>
          <tbody>
            <tr class="ws-group"><th colspan="3">Money in</th></tr>
            <tr><th scope="row">Income<span class="ws-hint">Paychecks and other deposits, not transfers</span></th>
<td><input class="ws-in" inputmode="decimal" data-k="income-last" aria-label="Income, last month" placeholder="0"></td><td><input class="ws-in" inputmode="decimal" data-k="income-next" aria-label="Income, next month" placeholder="0"></td></tr>
            <tr class="ws-group"><th colspan="3">Money out</th></tr>
{rows_html()}
          </tbody>
          <tfoot>
            <tr><th scope="row">Total out</th><td id="out-last">0.00</td><td id="out-next">0.00</td></tr>
            <tr class="left"><th scope="row">Left over</th><td id="left-last">0.00</td><td id="left-next">0.00</td></tr>
          </tfoot>
        </table>
        <div class="sheet-tools">
          <button type="button" class="btn btn-primary" id="print">Print worksheet</button>
          <button type="button" class="linkbtn" id="clear">Clear numbers</button>
        </div>
        <p class="sheet-note">Your numbers stay in this browser on this device. Nothing is sent anywhere. Use whatever currency you budget in.</p>
      </form>
    </div>
  </section>

  <section class="pf-sec no-print" aria-labelledby="bt-h">
    <div class="wrap">
      <h2 class="pf-h2" id="bt-h">Rather not sort a spreadsheet every month?</h2>
      <p class="pf-sub">Budget Tracker is the budget app we make. It does the sorting above with the same file from your bank, and it still never asks for your bank login.</p>
      <div class="bt-card">
        <div class="bt-img"><img src="../assets/budget-tracker-import.png" width="780" height="584" decoding="async"
          alt="Budget Tracker Quick Import: import a bank CSV file. Your file is processed on this device only. Choose CSV or OFX file."></div>
        <div>
          <span class="bt-tag">Budget Tracker</span>
          <h3>Import the statement, check the rows, done</h3>
          <ul>
            <li>Choose a CSV or OFX file from your bank, or paste rows</li>
            <li>Preview every row and its suggested category before anything is saved</li>
            <li>Bills, savings goals and a debt payoff plan in the same app</li>
            <li>No bank login, no account, works offline</li>
          </ul>
          <div class="bt-actions">
            <a class="btn btn-primary js-product-cta" href="{PRODUCT}">See Budget Tracker</a>
            <a class="btn btn-ghost js-demo-cta" href="{DEMO}">Try it with a sample statement</a>
          </div>
          <p class="bt-fine">$29.99 once, plus VAT in the UK &amp; EU. No subscription. The free demo includes a sample bank statement, so you can try the import before you buy.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="pf-sec no-print" id="faq" aria-labelledby="faq-h">
    <div class="wrap pf-faq">
      <h2 class="pf-h2" id="faq-h">Questions</h2>
      <div class="faq-list" style="margin-top:1.5rem">
{faq_html()}
      </div>
    </div>
  </section>

</main>

<footer class="site-foot"></footer>

<script>
(function () {{
  var KEY = 'ct-statement-budget-v1';
  var inputs = document.querySelectorAll('#sheet input[data-k]');
  var data = {{}};
  try {{ data = JSON.parse(localStorage.getItem(KEY) || '{{}}') || {{}}; }} catch (e) {{ data = {{}}; }}
  function num(v) {{ var n = parseFloat(String(v || '').replace(/[^0-9.\\-]/g, '')); return isNaN(n) ? 0 : n; }}
  function fmt(n) {{ return n.toLocaleString(undefined, {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }}); }}
  function total() {{
    ['last', 'next'].forEach(function (col) {{
      var out = 0, inc = 0;
      inputs.forEach(function (i) {{
        var k = i.dataset.k;
        if (k === 'income-' + col) inc = num(i.value);
        else if (k.slice(-col.length - 1) === '-' + col) out += num(i.value);
      }});
      var left = inc - out;
      document.getElementById('out-' + col).textContent = fmt(out);
      var el = document.getElementById('left-' + col);
      el.textContent = fmt(left);
      el.classList.toggle('neg', left < 0);
    }});
  }}
  inputs.forEach(function (i) {{
    if (data[i.dataset.k] != null) i.value = data[i.dataset.k];
    i.addEventListener('input', function () {{
      if (i.value) data[i.dataset.k] = i.value; else delete data[i.dataset.k];
      try {{ localStorage.setItem(KEY, JSON.stringify(data)); }} catch (e) {{}}
      total();
    }});
  }});
  total();
  document.getElementById('print').addEventListener('click', function () {{ window.print(); }});
  document.getElementById('clear').addEventListener('click', function () {{
    data = {{}}; try {{ localStorage.removeItem(KEY); }} catch (e) {{}}
    inputs.forEach(function (i) {{ i.value = ''; }}); total();
  }});

  function track(name, params) {{ if (typeof window.ctTrack === 'function') window.ctTrack(name, params || {{}}); }}
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    if (a.classList.contains('js-product-cta')) track('CtaClick', {{ cta: 'statement-guide-budget-page' }});
    else if (a.classList.contains('js-demo-cta')) track('CtaClick', {{ cta: 'statement-guide-budget-demo' }});
  }});
}})();
</script>
<script src="../app.js?v=20261014g" defer></script>
<script src="../meta-pixel.js" defer></script>
{CF_BEACON}
</body>
</html>
'''

if __name__ == "__main__":
    OUT_DIR.mkdir(exist_ok=True)
    import chrome
    page = chrome.apply(PAGE, "../", "&copy; 2026 CleartrackApps.")
    (OUT_DIR / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote {OUT_DIR / 'index.html'} ({len(page)} bytes)")
