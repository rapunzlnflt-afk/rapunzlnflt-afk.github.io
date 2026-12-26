#!/usr/bin/env python3
"""Generates /holiday-pet-sitter-checklist/index.html: a free, printable
checklist for leaving a pet with a sitter over Christmas and the holidays.

Written for searches like "holiday pet sitter checklist" and "leaving my dog
with a sitter for Christmas". Checks are kept only in this browser's local
storage. The hazard items follow ASPCA Animal Poison Control guidance and the
page links to it. Re-run after build.py; it writes only into
./holiday-pet-sitter-checklist/.
"""
import json
import pathlib

from ct_beacon import CF_BEACON

ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "holiday-pet-sitter-checklist"
URL = "https://cleartrackapps.com/holiday-pet-sitter-checklist/"
APP = "https://cleartrackapps.com/go/pawfolio-app/?src=holiday-page"
DEMO = "https://cleartrackapps.com/go/pawfolio-demo/?src=holiday-page"

ASPCA = "https://www.aspca.org/pet-care/general-pet-care/holiday-safety-tips"
ASPCA_NEWS = "https://www.aspca.org/news/top-ten-holiday-pet-hazards-watch-out"
ASPCA_PRESS = "https://www.aspca.org/about-us/press-releases/turkey-tinsel-mistletoe"
ASPCA_NYE = "https://www.aspca.org/news/ring-pet-safe-new-year-these-expert-safety-tips"
# ID tags, microchips, closed doors and gates (the New Year page doesn't cover these).
ASPCA_DOORS = "https://www.aspca.org/news/how-have-fantastic-fourth-july-your-pets"
# Soft music, indoor room, cleaning up after fireworks.
ASPCA_FIREWORKS = "https://www.aspca.org/pet-care/general-pet-care/fourth-july-safety-tips"
# "Quiet, sheltered and escape-proof area" during fireworks.
ASPCA_ROOM = "https://www.aspca.org/pet-care/general-pet-care/hot-weather-safety-tips"
APCC = "https://www.aspca.org/pet-care/animal-poison-control"

TITLE = "Holiday Pet Sitter Checklist: Free Printable"
DESC = ("A free printable checklist for leaving your pet with a sitter over Christmas: "
        "what to book, stock, write down and pet-proof before you go. No signup.")

# (section title, when, [(item id, bold lead, detail)])
SECTIONS = [
    ("Two to three weeks before", "Book and check", [
        ("book", "Book every day you're away.",
         "Include travel days, and ask whether the sitter can stay on if your flight home is delayed."),
        ("late", "Agree on a late-return plan.",
         "Put it in writing: who covers the extra visits, and what they cost."),
        ("meet", "Set up a meet-and-greet.",
         "Your pet gets to know the sitter, and the sitter sees where everything is kept."),
        ("vet", "Check your vet's holiday hours.",
         "Find the nearest 24-hour emergency vet too, and save both numbers."),
        ("refill", "Refill prescriptions now.",
         "Clinics and pharmacies keep short hours over the holidays."),
        ("chip", "Check the ID tag and microchip record.",
         "Both should have a phone number that reaches you while you travel."),
    ]),
    ("The week before", "Write it down", [
        ("stock", "Stock up for the whole trip plus a few extra days.",
         "Food, treats, litter and every medication, labeled by pet."),
        ("routine", "Write down the routine.",
         "Feeding times and amounts, walks or litter, bedtime, and anything that might worry a stranger."),
        ("meds", "Write down each medication.",
         "Name, dose, time and how you give it. Ask your vet what the sitter should do if a dose is missed or refused, and write that down too."),
        ("backup", "Name a local backup contact.",
         "Someone nearby who can make decisions if you're on a plane or out of signal."),
        ("care", "Decide how much emergency care you approve.",
         "Write down a dollar limit so the sitter doesn't have to wait to reach you."),
        ("updates", "Agree on updates.",
         "How often the sitter will text, and whether you'd like photos."),
    ]),
    ("Holiday hazards", "Pet-proof before you go", [
        ("lilies", "Keep lilies out of a home with a cat.",
         "Many lilies used in holiday bouquets can cause kidney failure in cats."),
        ("plants", "Put holly, mistletoe and poinsettias out of reach.",
         "They can upset your pet's stomach, and holly and mistletoe can cause more serious problems."),
        ("tinsel", "Skip the tinsel.",
         "Swallowed tinsel and ribbon can block the digestive tract and may need surgery."),
        ("food", "Keep chocolate and food gifts out from under the tree.",
         "Sugar-free sweets with xylitol are dangerous too, especially for dogs."),
        ("tree", "Anchor the tree, cover the tree water, and tuck cords away.",
         "Chewed wires can shock, and tree water can make pets sick."),
        ("house", "Tell the sitter about the decorations.",
         "Whether lights go on or off, which rooms stay closed, and whether the tree needs water."),
        ("poison", "Add a pet poison line to your contact list.",
         "ASPCA Animal Poison Control is (888) 426-4435. A consultation fee may apply."),
    ]),
    ("New Year's Eve", "Plan for the noise", [
        ("nye-noise", "Plan for fireworks and noisemakers.",
         "Ask the sitter to keep pets indoors with soft music on, and to check on them."),
        ("nye-room", "Set up a quiet, escape-proof room.",
         "Use a bedroom or another room your pet knows, with the windows shut. Add blankets, and show the sitter."),
        ("nye-tags", "Check ID tags and microchip info again.",
         "Tags on, and your current phone number on both, in case a scared pet bolts."),
        ("nye-doors", "Keep doors and gates shut during parties.",
         "Know where each pet is before anyone opens the door."),
        ("nye-alcohol", "Keep alcohol well out of reach.",
         "It can cause vomiting and unsteady walking, and in severe cases a major drop in blood pressure and body temperature."),
        ("nye-debris", "Clear fireworks debris before pets go back out.",
         "Fireworks contain chemicals and heavy metals, and eating them is very dangerous for pets."),
    ]),
    ("The day you leave", "Hand it over", [
        ("layout", "Lay out food, medications and the leash.",
         "Put them where the sitter will look first."),
        ("post", "Leave the written instructions somewhere obvious.",
         "The fridge works. Send the sitter a photo of them too."),
        ("last", "Note when each pet last ate and had medication.",
         "So the sitter knows exactly where to pick up."),
        ("reach", "Send your travel dates and how to reach you.",
         "Include the times you'll be in the air or driving."),
    ]),
]

FAQ = [
    ("When should I book a holiday pet sitter?",
     "As soon as your dates are set. December books up early, and a meet-and-greet before the "
     "holiday week gives your pet time to get used to the sitter."),
    ("How much extra food and medication should I leave?",
     "Enough for the whole trip plus a few extra days. Winter flights get delayed, and stores, "
     "pharmacies and vet clinics keep short hours over the holidays."),
    ("What should I tell my sitter about my pet's medications?",
     "The name, the dose, the time, and how you usually give it. Ask your vet what to do if a "
     "dose is missed or refused, and write their answer on the instructions."),
    ("Is this checklist really free?",
     "Yes. No signup and no email. Your checkmarks are saved only in this browser on this device, "
     "and nothing is sent anywhere."),
    ("Can my sitter let me know when they've given a dose?",
     "With Pawfolio Complete, yes. You send the sitter a private link, they tap Given or Skip, "
     "and you see it in your app. The sitter doesn't need an account. Pawfolio Free already "
     "tracks doses and reminders for you, and lets you send your sitter a full care sheet."),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# Extra bits for one section: an anchor to link to, and its own source line.
SECTION_ID = {"New Year's Eve": "new-years-eve"}
SECTION_SRC = {
    "New Year's Eve": f'''
        <p class="hc-src">From ASPCA guidance: <a href="{ASPCA_NYE}" target="_blank" rel="noopener">New Year's tips</a>,
          <a href="{ASPCA_FIREWORKS}" target="_blank" rel="noopener">fireworks noise and cleanup</a>,
          <a href="{ASPCA_ROOM}" target="_blank" rel="noopener">an escape-proof space</a>, and
          <a href="{ASPCA_DOORS}" target="_blank" rel="noopener">doors, ID tags and microchips</a>.</p>
        <p class="hc-pf hc-hide-print"><strong>Pet owners:</strong> before New Year's Eve, add your pet's care details to Pawfolio Free and tap Send to a sitter.
          They get the whole care sheet with tap-to-call numbers. No trial, no time limit.
          <a href="{APP}">Open Pawfolio Free</a></p>''',
}


def section_html(i, sec):
    title, kicker, items = sec
    anchor = f' id="{SECTION_ID[title]}"' if title in SECTION_ID else ""
    lis = "\n".join(
        f'''          <li><label class="ck"><input type="checkbox" data-k="{k}"><span class="box" aria-hidden="true"></span>'''
        f'''<span class="ck-t"><strong>{esc(b)}</strong> {esc(d)}</span></label></li>'''
        for k, b, d in items)
    return f'''
      <section class="hc-sec"{anchor}>
        <p class="hc-kicker">{i}. {kicker}</p>
        <h3>{title}</h3>
        <ul class="hc-list">
{lis}
        </ul>{SECTION_SRC.get(title, "")}
      </section>'''


def faq_html():
    return "\n".join(
        f'''      <details class="faq-item"><summary>{esc(q)}<span class="chev" aria-hidden="true">&#9662;</span></summary><p>{esc(a)}</p></details>'''
        for q, a in FAQ)


FAQ_LD = json.dumps({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
}, ensure_ascii=False)

N_ITEMS = sum(len(s[2]) for s in SECTIONS)
CHECKLIST = "".join(section_html(i + 1, s) for i, s in enumerate(SECTIONS))

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#f6f4f1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#16191d" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="Holiday pet sitter checklist (free printable)">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/holiday-pet-sitter-checklist/og-holiday.png">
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
  /* Page colors: warm off-white with a muted pine accent and a cranberry touch (this page only). */
  body.hc-page {{
    --color-bg: #f6f4f1; --color-bg-alt: #eeebe6; --color-surface: #ffffff; --color-surface-2: #faf9f7;
    --color-border: #e3dfd8; --color-border-strong: #d2ccc2; --color-text: #26282a; --color-text-muted: #5e6265;
    --color-primary: #3f6a5a; --color-primary-hover: #33584a; --color-focus: #3f6a5a;
    --hc-accent: #3f6a5a; --hc-soft: #e7efe9; --hc-berry: #9a4b4b;
    background: var(--color-bg);
  }}
  [data-theme='dark'] body.hc-page {{
    --color-bg: #16191d; --color-bg-alt: #1c2025; --color-surface: #1f2328; --color-surface-2: #242930;
    --color-border: #343a42; --color-border-strong: #444b55; --color-text: #e1e4e8; --color-text-muted: #a0a7b0;
    --color-primary: #9cc4b3; --color-primary-hover: #b3d4c6; --color-focus: #9cc4b3;
    --hc-accent: #9cc4b3; --hc-soft: #22302b; --hc-berry: #d99a9a;
  }}
  @media (prefers-color-scheme: dark) {{
    :root:not([data-theme='light']) body.hc-page {{
      --color-bg: #16191d; --color-bg-alt: #1c2025; --color-surface: #1f2328; --color-surface-2: #242930;
      --color-border: #343a42; --color-border-strong: #444b55; --color-text: #e1e4e8; --color-text-muted: #a0a7b0;
      --color-primary: #9cc4b3; --color-primary-hover: #b3d4c6; --color-focus: #9cc4b3;
      --hc-accent: #9cc4b3; --hc-soft: #22302b; --hc-berry: #d99a9a;
    }}
  }}
  body.hc-page .site-head {{ background: color-mix(in srgb, var(--color-bg) 92%, transparent); }}
  .hc-hero {{ padding: clamp(1.75rem, 5vw, 3rem) 0 .5rem; text-align: center; }}
  .hc-eyebrow {{ display: inline-block; font-size: .8rem; font-weight: 600; letter-spacing: .08em; text-transform: uppercase;
    color: var(--hc-berry); }}
  .hc-hero h1 {{ font-family: Zodiak, Georgia, serif; font-weight: 700;
    font-size: clamp(1.9rem, 5.6vw, 3.1rem); letter-spacing: -.02em; line-height: 1.1; max-width: 18ch; margin: .5rem auto 0; }}
  .hc-lede {{ max-width: 48ch; margin: .9rem auto 0; font-size: clamp(1rem, 2.2vw, 1.1rem); color: var(--color-text-muted); }}
  .hc-sec-wrap {{ padding: clamp(1.25rem, 4vw, 2.5rem) 0; }}
  .hc-alt {{ background: color-mix(in srgb, var(--color-bg-alt) 70%, transparent); }}
  .hc-h2 {{ font-family: Zodiak, Georgia, serif; font-weight: 700; letter-spacing: -.015em;
    font-size: clamp(1.45rem, 4vw, 2.1rem); max-width: 26ch; line-height: 1.15; }}
  .hc-sub {{ max-width: 54ch; margin-top: .6rem; color: var(--color-text-muted); }}

  .sheet {{ max-width: 46rem; margin: 1rem auto 0; background: var(--color-surface);
    border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: clamp(1.1rem, 4vw, 2rem); }}
  .sheet-top {{ display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: .4rem 1rem; }}
  .sheet-title {{ font-family: Zodiak, Georgia, serif; font-weight: 700; font-size: 1.45rem; margin: 0; }}
  .hc-progress {{ font-size: .9rem; font-weight: 600; color: var(--hc-accent); margin: 0; }}
  .hc-sec h3 {{ font-family: inherit; font-weight: 600; font-size: 1.05rem; margin: 0 0 .5rem;
    padding-bottom: .35rem; border-bottom: 2px solid var(--hc-accent); color: var(--color-text); }}
  .hc-sec {{ margin-top: 1.5rem; }}
  .hc-sec[id] {{ scroll-margin-top: 7.5rem; }}
  .hc-kicker {{ margin: 0 0 .15rem; font-size: .78rem; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--hc-berry); }}
  .hc-list {{ list-style: none; margin: 0; padding: 0; }}
  .hc-list li + li {{ border-top: 1px solid var(--color-border); }}
  .ck {{ display: flex; gap: .75rem; align-items: flex-start; padding: .7rem 0; cursor: pointer; }}
  .ck input {{ position: absolute; opacity: 0; width: 1px; height: 1px; pointer-events: none; }}
  .ck .box {{ flex: 0 0 auto; width: 1.25rem; height: 1.25rem; margin-top: .12rem; border-radius: 5px;
    border: 1.5px solid var(--color-border-strong); background: var(--color-surface); display: grid; place-items: center; }}
  .ck input:checked + .box {{ background: var(--hc-accent); border-color: var(--hc-accent); }}
  .ck input:checked + .box::after {{ content: ""; width: .35rem; height: .65rem; margin-top: -.12rem;
    border: solid var(--color-surface); border-width: 0 2px 2px 0; transform: rotate(45deg); }}
  .ck input:focus-visible + .box {{ outline: 2px solid var(--color-focus); outline-offset: 2px; }}
  .ck-t {{ min-width: 0; line-height: 1.45; color: var(--color-text-muted); }}
  .ck-t strong {{ color: var(--color-text); font-weight: 600; }}
  .ck input:checked ~ .ck-t strong {{ text-decoration: line-through; text-decoration-color: var(--color-text-muted); }}
  .sheet-tools {{ display: flex; flex-wrap: wrap; align-items: center; gap: .6rem 1.4rem; margin-top: 1.4rem; }}
  .linkbtn {{ display: inline-flex; align-items: center; background: none; border: 0; padding: .4rem 0; font: inherit; font-weight: 600;
    color: var(--color-primary); cursor: pointer; text-decoration: underline; text-underline-offset: 3px; }}
  .hc-note {{ margin: .9rem 0 0; font-size: .88rem; color: var(--color-text-muted); }}
  .hc-src {{ margin: 1rem 0 0; font-size: .85rem; color: var(--color-text-muted); }}
  .hc-src a, .hc-note a {{ color: inherit; text-decoration: underline; text-underline-offset: 2px; }}

  .hc-pf {{ margin: 1rem 0 0; padding: .85rem 1rem; border-radius: var(--radius-lg); background: var(--hc-soft);
    font-size: .95rem; line-height: 1.5; color: var(--color-text); }}
  .hc-pf a {{ display: inline-block; font-weight: 600; color: var(--hc-accent); text-decoration: underline; text-underline-offset: 3px; }}

  .hc-cards {{ display: grid; gap: 1rem; margin-top: 1.4rem; }}
  @media (min-width: 760px) {{ .hc-cards {{ grid-template-columns: 1fr 1fr; }} }}
  .hc-card {{ background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-lg);
    padding: 1.25rem 1.3rem; display: flex; flex-direction: column; }}
  .hc-card h3 {{ font-family: inherit; font-weight: 600; font-size: 1.1rem; margin: 0; }}
  .hc-card p {{ margin: .45rem 0 0; color: var(--color-text-muted); }}
  .hc-card .hc-tag {{ display: inline-block; margin-bottom: .5rem; font-size: .72rem; font-weight: 700; letter-spacing: .05em;
    text-transform: uppercase; padding: .25em .6em; border-radius: 999px; background: var(--hc-soft); color: var(--hc-accent); align-self: flex-start; }}
  .hc-card a.hc-go {{ margin-top: auto; padding-top: .9rem; font-weight: 600; color: var(--hc-accent);
    text-decoration: underline; text-underline-offset: 3px; }}
  .hc-actions {{ display: flex; flex-wrap: wrap; gap: .7rem; margin-top: 1.4rem; }}
  .hc-fine {{ margin-top: .7rem; font-size: .88rem; color: var(--color-text-muted); }}

  .print-only {{ display: none; }}
  @media print {{
    @page {{ margin: 11mm; }}
    body {{ background: #fff !important; color: #000 !important; }}
    .site-head, .site-foot, .hc-hero, .hc-hide-print, .sheet-tools, .skip, .faq, .hc-more {{ display: none !important; }}
    .hc-sec-wrap {{ padding: 0 !important; background: none !important; }}
    .sheet {{ border: 0; padding: 0; margin: 0; max-width: none; background: none; font-size: 8.4pt; }}
    .sheet-title {{ font-size: 15pt; }}
    .print-only {{ display: block; font-size: 8.5pt; color: #333; font-weight: 600; margin: 0; }}
    .hc-progress {{ display: none; }}
    .hc-sec {{ margin-top: .3rem; break-inside: avoid; }}
    .hc-sec .hc-src {{ margin-top: .15rem; }}
    .hc-sec h3 {{ font-size: 10.5pt; margin-bottom: .15rem; padding-bottom: .15rem; border-color: #6d8b7f; }}
    .hc-kicker {{ font-size: 7pt; margin: 0; line-height: 1.3; color: #7a3a3a; }}
    .hc-list li + li {{ border-color: #ddd; }}
    .ck {{ padding: .07rem 0; gap: .45rem; line-height: 1.25; }}
    .ck-t {{ line-height: 1.3; }}
    .ck .box {{ width: 10pt; height: 10pt; border: 1px solid #555; border-radius: 2px; background: #fff !important;
      -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .ck input:checked + .box::after {{ border-color: #000; width: 3pt; height: 6pt; }}
    .ck-t, .ck-t strong {{ color: #000; }}
    .ck input:checked ~ .ck-t strong {{ text-decoration: none; }}
    .hc-src {{ font-size: 7.5pt; color: #444; margin-top: .5rem; }}
  }}
</style>
</head>
<body class="hc-page">
<a class="skip" href="#top">Skip to content</a>

<header class="site-head"></header>

<main id="top">
  <section class="hc-hero">
    <div class="wrap">
      <span class="hc-eyebrow">Free printable &middot; No signup</span>
      <h1>Holiday pet sitter checklist</h1>
      <p class="hc-lede">Leaving your pet with a sitter over Christmas or New Year's? Check things off as you go, then print it for the fridge.</p>
    </div>
  </section>

  <section class="hc-sec-wrap" aria-label="Checklist">
    <div class="wrap">
      <form class="sheet" id="sheet" onsubmit="return false">
        <div class="sheet-top">
          <p class="sheet-title">Holiday Pet Sitter Checklist</p>
          <p class="hc-progress" id="progress" aria-live="polite">0 of {N_ITEMS} done</p>
          <p class="print-only">Free checklist from cleartrackapps.com/holiday-pet-sitter-checklist</p>
        </div>
{CHECKLIST}
        <p class="hc-src">Hazard items follow <a href="{ASPCA}" target="_blank" rel="noopener">ASPCA holiday safety tips</a> and the
          <a href="{ASPCA_NEWS}" target="_blank" rel="noopener">ASPCA Animal Poison Control Center's holiday hazards list</a>.
          This checklist isn't veterinary advice. Ask your vet about your own pet.</p>
        <div class="sheet-tools">
          <button type="button" class="btn btn-primary" id="print">Print checklist</button>
          <button type="button" class="linkbtn" id="clear">Clear checkmarks</button>
        </div>
        <p class="hc-note hc-hide-print">Your checkmarks stay in this browser on this device. Nothing is sent anywhere.</p>
      </form>
    </div>
  </section>

  <section class="hc-sec-wrap hc-alt hc-more" aria-labelledby="next-h">
    <div class="wrap">
      <h2 class="hc-h2" id="next-h">Then write the instructions your sitter will read</h2>
      <p class="hc-sub">The checklist gets you ready. Your sitter still needs the details in one place: your numbers, the vet, and each pet's feeding and medications.</p>
      <div class="hc-cards">
        <div class="hc-card">
          <span class="hc-tag">Free sheet</span>
          <h3>Pet sitter instructions</h3>
          <p>Fill it in on screen with each pet's photo, feeding, walks and meds, then print it. Or print it blank and write it by hand.</p>
          <a class="hc-go" href="../pet-sitter-instructions/">Fill in the sitter sheet</a>
        </div>
        <div class="hc-card">
          <span class="hc-tag">Free chart</span>
          <h3>Pet medication chart</h3>
          <p>Every dose for every pet, with times the sitter can check off while you're away.</p>
          <a class="hc-go" href="../pet-medication-chart/">Make a medication chart</a>
        </div>
      </div>
    </div>
  </section>

  <section class="hc-sec-wrap hc-more" aria-labelledby="pf-h">
    <div class="wrap">
      <h2 class="hc-h2" id="pf-h">Keep it all in your phone for next time</h2>
      <p class="hc-sub">Pawfolio is the pet records app we make. It keeps your pets' care in one place, on your phone, so next holiday you're not starting from scratch.</p>
      <div class="hc-cards">
        <div class="hc-card">
          <span class="hc-tag">Pawfolio Free</span>
          <h3>Free to use, for as long as you like</h3>
          <p>Pet profiles, medications, dose tracking and reminders, and your pet sitter info for unlimited pets. Tap Send to a sitter and they get the whole care sheet with tap-to-call numbers.</p>
          <a class="hc-go" href="{APP}">Open Pawfolio Free</a>
        </div>
        <div class="hc-card">
          <span class="hc-tag">Pawfolio Complete</span>
          <h3>Know each dose was given</h3>
          <p>Send your sitter a private link. They tap Given or Skip, and you see it in your app while you're away. The sitter doesn't need an account. $4.99 a month or $29.99 a year.</p>
          <a class="hc-go" href="../pawfolio/sitter-sharing/">See how dose sharing works</a>
        </div>
      </div>
      <div class="hc-actions">
        <a class="btn btn-primary" href="{APP}">Get Pawfolio Free</a>
        <a class="btn btn-ghost" href="{DEMO}">Try the demo</a>
      </div>
      <p class="hc-fine">No app store and no account. It saves on your phone and works offline.</p>
    </div>
  </section>

  <section class="faq" id="faq" aria-labelledby="faq-h">
    <div class="wrap faq-wrap">
      <h2 id="faq-h" class="sec-title">Questions</h2>
      <div class="faq-list">
{faq_html()}
      </div>
    </div>
  </section>
</main>

<footer class="site-foot"></footer>

<script>
(function () {{
  var KEY = 'ct-holiday-checklist-v1';
  var boxes = document.querySelectorAll('#sheet input[type=checkbox]');
  var prog = document.getElementById('progress');
  var data = {{}};
  try {{ data = JSON.parse(localStorage.getItem(KEY) || '{{}}') || {{}}; }} catch (e) {{ data = {{}}; }}
  function count() {{
    var n = 0; boxes.forEach(function (b) {{ if (b.checked) n++; }});
    prog.textContent = n === boxes.length ? 'All done. Enjoy your trip.' : n + ' of ' + boxes.length + ' done';
  }}
  boxes.forEach(function (b) {{
    b.checked = !!data[b.dataset.k];
    b.addEventListener('change', function () {{
      if (b.checked) data[b.dataset.k] = 1; else delete data[b.dataset.k];
      try {{ localStorage.setItem(KEY, JSON.stringify(data)); }} catch (e) {{}}
      count();
    }});
  }});
  count();
  document.getElementById('print').addEventListener('click', function () {{ window.print(); }});
  document.getElementById('clear').addEventListener('click', function () {{
    data = {{}}; try {{ localStorage.removeItem(KEY); }} catch (e) {{}}
    boxes.forEach(function (b) {{ b.checked = false; }}); count();
  }});
}})();
</script>
<script src="../app.js?v=20261014g" defer></script>
{CF_BEACON}
</body>
</html>
'''

if __name__ == "__main__":
    OUT_DIR.mkdir(exist_ok=True)
    import chrome
    PAGE = chrome.apply(PAGE, "../", "&copy; 2026 CleartrackApps. Pawfolio&trade; is a trademark of CleartrackApps.",
                        toggle=True)
    (OUT_DIR / "index.html").write_text(PAGE, encoding="utf-8")
    print(f"wrote {OUT_DIR / 'index.html'} ({N_ITEMS} items)")
