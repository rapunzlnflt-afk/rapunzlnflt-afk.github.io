#!/usr/bin/env python3
"""Generates /medrecords/index.html, the MedRecords product page.

Same shape as /pawfolio/ (build_pawfolio.py): hero with the real app, one
Free / Max / Care comparison, three pictures, then questions. MedRecords Free is the
everyday app with no purchase; MedRecords Max is the Lemon Squeezy subscription
($4.99 a month or $29.99 a year) that adds caregiver dose sharing, Medical
Records, Vitals, Timeline, visit notes and Medical Spending (yearly costs,
deductibles and HSA / FSA / HRA balances).

Buy links use the tracked /go/medrecords-max/ redirect; app links use
/go/medrecords-app/, so clicks stay countable in Cloudflare. Screenshots come
from the real app filled with a sample family (assets/medrecords-*.png).
Re-run after build.py; it writes only into ./medrecords/.
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
OUT_DIR = ROOT / "medrecords"
DEMO = "https://cleartrackapps.com/medical-records-demo/"
BUY = "https://cleartrackapps.com/go/medrecords-max/"
BUY_CARE = "https://cleartrackapps.com/go/medrecords-care/"
APP = "https://cleartrackapps.com/go/medrecords-app/?src=medrecords-page"
PRICE_YEAR = "$29.99"
PRICE_MONTH = "$4.99"
CARE_YEAR = "$49.99"
CARE_MONTH = "$7.99"

from ct_beacon import CF_BEACON

TITLE = "MedRecords \u2014 your family's medications and doctor visits, on your phone"
DESC = ("Medications, dose reminders, doctors, appointments and insurance cards for up to six family members, "
        "in one offline app. No account, no ads, and your records stay on your phone. "
        "Free to use. MedRecords Max is $4.99 a month or $29.99 a year. MedRecords Care, with a daily care log "
        "caregivers share, is $7.99 a month or $49.99 a year.")

FREE_FEATURES = [
    ("Up to 6 family members", ""),
    ("Medications &amp; dose reminders", ""),
    ("Dose history", ""),
    ("Appointments &amp; reminders", ""),
    ("Doctors, pharmacies &amp; emergency contacts", ""),
    ("Insurance cards", ""),
    ("Health notes, flagged for the doctor", ""),
    ("Print, back up and export", ""),
]

PAID_FEATURES = [
    ("As many family members as you need", ""),
    ("Share doses with caregivers", ""),
    ("Medical Records: labs, scans &amp; documents", ""),
    ("Vitals", ""),
    ("Timeline", ""),
    ("Visit notes", ""),
    ("Medical Spending: deductibles &amp; HSA, FSA or HRA balances", ""),
]

FAQ = [
    ("Is this in the App Store?",
     "No, and that's deliberate. You open a link on your phone and add it to your home screen \u2014 "
     "about two minutes. After that it behaves like any other app icon, and it opens with no internet."),
    ("Does it work without signal?",
     "Yes. Your records live on your phone, so a clinic basement or a hospital waiting room with no "
     "signal doesn't matter. Phone reminders and sharing doses with a caregiver need a connection."),
    ("Where is my family's information stored?",
     "On your phone. There's no account and no server holding your records. If you turn on reminders "
     "or share doses with a caregiver, only the medication name, who it's for and the dose times go to "
     "the MedRecords reminder service. With MedRecords Care, when you share someone's care log, their "
     "first name, their conditions (you can turn that off) and the entries caregivers log are kept on "
     "the MedRecords service so every caregiver sees them. The entries you log stay on your phone unless "
     "you turn on Caregivers see entries I log. Nothing else in your records leaves your phone."),
    ("What do I get for free?",
     "Up to six family members, medications with dose reminders and dose history, appointments, doctors, "
     "pharmacies, emergency contacts, insurance cards, health notes, printing and backups. No card, "
     "no ads and no time limit."),
    ("How does sharing doses with a caregiver work?",
     "With MedRecords Max, you text or email a caregiver a link to the medications you choose. They get a reminder "
     "when a dose is due and tap Given or Skip on their own phone. "
     "They don't need an account, and they see nothing else in your records. Send the same link to as many "
     "caregivers as you like, like a sibling, an aide or a neighbor. Each one adds their first name, so you "
     "see who gave each dose."),
    ("What does Medical Spending track?",
     "With MedRecords Max, you add each medical cost for the year: your share, what insurance paid, and whether "
     "it came from your own money or an HSA, FSA or HRA. Medical Spending shows how much of each person's "
     "deductible and out-of-pocket max is met, what's left in each account, and which claims you still need "
     "to send or are waiting to be paid back. Enter your FSA's last day to use the money, and it warns you "
     "once that's under 90 days away. Print a yearly summary or export a spreadsheet."),
    ("Is Medical Spending tax or benefits advice?",
     "No. The totals come from what you enter, and the app doesn't know your plan's rules. It keeps track "
     "and reminds you. Your insurer's statements and your plan or benefits administrator have the final word "
     "on what counts toward your deductible, what's eligible and when your FSA money runs out."),
    ("What does MedRecords Care add?",
     "Everything in Max, plus a daily care log for the person you look after. Log meals and snacks, PT "
     "and OT, bathing, changing clothes and cleaning, mood from 1 to 10 and awareness, each with notes, "
     "and mark anything the patient declined. Share the log, and every caregiver logs from their own "
     "phone and sees each other's entries, along with the patient's conditions."),
    ("Do caregivers need to pay or sign up?",
     "No. Caregivers join free with the same link you use for dose sharing. They don't need an account "
     "or the app, and they see only the medications and care log you share for that person."),
    ("How do I upgrade?",
     "MedRecords Max is $4.99 a month or $29.99 a year. MedRecords Care is $7.99 a month or $49.99 a "
     "year. Your license key arrives by email. Open MedRecords, tap Get MedRecords Max in the menu, and "
     "paste the key. One key works on up to 3 devices."),
    ("I have MedRecords Max. How do I switch to Care?",
     "Open the manage-subscription link in your MedRecords Max purchase email and pick a Care option. "
     "You pay only the difference, and you keep the same key. No Care option there, or can't find the email? Email "
     "cleartrackapps@gmail.com and we'll switch it for you."),
    ("What happens if I cancel?",
     "Your records stay. Medical Records, vitals, visit notes and medical spending stay visible, printable and exportable. "
     "You just can't add new ones until you subscribe again, and caregiver sharing and the shared care "
     "log stop. Nothing is deleted."),
    ("I already bought Medical Records Keeper. Am I losing anything?",
     "No. Anyone who was already using the app keeps MedRecords Max and MedRecords Care for good, "
     "including everyone who bought it on Etsy or Gumroad. You don't need a code and you don't need to "
     "contact me."),
    ("What if it isn't for me?",
     "Start with MedRecords Free \u2014 there's nothing to lose and no card involved. If you upgrade and "
     "change your mind, cancel any time. On the yearly plan, email cleartrackapps@gmail.com within 30 days "
     "for a full refund. Your records stay in MedRecords Free."),
]


CARE_FEATURES = [
    "Daily care log: meals and snacks, PT and OT, bathing, changing clothes and cleaning",
    "Mood from 1 to 10 and awareness, each with notes",
    "Mark anything the patient declined",
    "Caregivers log from their own phone and see each other's entries",
    "Conditions shared with caregivers",
]


def care_list():
    return "\n".join(f"            <li>{t}</li>" for t in CARE_FEATURES)


def free_list():
    return "\n".join(f"            <li>{t}</li>" for t, _ in FREE_FEATURES)


def paid_list():
    return "\n".join(f"            <li>{t}</li>" for t, _ in PAID_FEATURES)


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
<link rel="canonical" href="https://cleartrackapps.com/medrecords/">
<meta property="og:type" content="product">
<meta property="og:site_name" content="CleartrackApps">
<meta property="og:url" content="https://cleartrackapps.com/medrecords/">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/assets/og-medical-records.png?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="MedRecords — family medications and doctor visits that work offline.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://cleartrackapps.com/assets/og-medical-records.png?v=2">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../assets/favicon-180.png" sizes="180x180">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<link rel="stylesheet" href="../base.css?v=20261014g">
<link rel="stylesheet" href="../style.css?v=20261014g">
<style>
  /* MedRecords page: same layout as /pawfolio/. Hero with the app, one
     Free / Max comparison, three pictures, then questions. */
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
  .pf-ticks li::before {{ content: "\\2713"; color: var(--accent-medical); font-weight: 700; margin-right: .4rem; }}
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
  .plan-top {{ border-top: 3px solid var(--accent-medical); }}
  .plan-name {{ font-weight: 600; font-size: 1.05rem; }}
  .plan-price {{ font-family: Zodiak, Georgia, serif; font-weight: 700; font-size: 2rem; margin-top: .35rem; }}
  .plan-price small {{ font-family: var(--font-body); font-size: .9rem; font-weight: 500; color: var(--color-text-muted); margin-left: .3rem; }}
  .plan-note {{ font-size: var(--text-sm); color: var(--color-text-muted); margin-top: .2rem; }}
  .plan ul {{ margin: 1.2rem 0 1.4rem; display: grid; gap: .55rem; font-size: var(--text-sm); }}
  .plan li {{ display: grid; grid-template-columns: 1.1rem 1fr; gap: .45rem; }}
  .plan li::before {{ content: "\\2713"; color: var(--accent-medical); font-weight: 700; }}
  .plan li.plus::before {{ content: "+"; }}
  .plan .btn {{ margin-top: auto; }}
  .plan-fine {{ font-size: var(--text-xs); color: var(--color-text-muted); margin-top: .8rem; }}
  .plan-fine a {{ color: var(--accent-medical); font-weight: 600; }}
  /* "MedRecords MAX": the tier's name mark. */
  .pf-tag {{ display: inline-block; vertical-align: .14em; margin-left: .15em;
    font-weight: 700; font-size: .66em; letter-spacing: .04em; text-transform: uppercase; line-height: 1;
    padding: .3em .5em .26em; border-radius: 999px;
    background: var(--accent-medical); color: var(--accent-medical-soft); white-space: nowrap; }}

  .looks {{ list-style: none; padding: 0; margin: 2rem 0 0; display: grid; gap: 1.25rem; }}
  .look {{ display: grid; grid-template-rows: auto 1fr; background: var(--color-surface);
    border: 1px solid var(--color-border); border-radius: var(--radius-lg); overflow: hidden;
    box-shadow: var(--shadow-sm); text-decoration: none; color: inherit; height: 100%;
    transition: box-shadow .22s var(--ease), border-color .22s var(--ease); }}
  a.look:hover {{ box-shadow: var(--shadow-md); border-color: var(--accent-medical); }}
  .look-img {{ aspect-ratio: 4 / 3; overflow: hidden; background: var(--color-surface-2); }}
  .look-img img {{ width: 100%; height: 100%; object-fit: cover; }}
  .look-img.top img {{ object-position: top; }}
  .look-body {{ padding: 1rem 1.1rem 1.15rem; }}
  .look-title {{ font-weight: 600; display: block; }}
  .look-title span {{ color: var(--accent-medical); }}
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
    text-transform: uppercase; color: var(--accent-medical); vertical-align: .1em; }}

  .pf-faq {{ max-width: 44rem; }}
  .foot-verse {{ font-family: Zodiak, Georgia, serif; font-size: .9rem; font-style: italic;
    line-height: 1.5; color: var(--color-text-muted); }}
  .foot-verse cite {{ font-style: normal; font-size: .82em; opacity: .8; white-space: nowrap; }}

  @media (min-width: 46rem) {{
    .plans {{ grid-template-columns: 1fr 1fr; align-items: stretch; }}
    .plans .plan:first-child {{ grid-column: 1 / -1; }}
    .looks {{ grid-template-columns: repeat(2, 1fr); }}
  }}
  @media (min-width: 62rem) {{
    .plans {{ grid-template-columns: repeat(3, 1fr); }}
    .plans .plan:first-child {{ grid-column: auto; }}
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
        <p class="eyebrow">MedRecords &mdash; for families &amp; caregivers</p>
        <h1 id="pf-h">Every medication and doctor visit for your family, on your phone.</h1>
        <p class="pf-lede">Medications, dose reminders, doctors, appointments and insurance cards for up to six people. Free, offline, with no account and no ads.</p>
        <div class="pf-actions">
          <a class="btn btn-primary btn-lg js-free-cta" href="{APP}">Open MedRecords Free</a>
          <a class="btn btn-ghost btn-lg" href="{DEMO}">Try the demo</a>
        </div>
        <ul class="pf-ticks">
          <li>Up to 6 family members</li>
          <li>Works offline</li>
          <li>No account</li>
          <li>No ads</li>
          <li>Records stay on your phone</li>
        </ul>
      </div>
      <div class="pf-shots">
        <figure class="pf-shot">
          <div class="pf-frame"><img src="../assets/medrecords-dashboard.png" width="780" height="1600" decoding="async"
            alt="MedRecords dashboard for Carol: one upcoming appointment, four active medications, two doctors."></div>
        </figure>
        <figure class="pf-shot">
          <div class="pf-frame"><img src="../assets/medrecords-medications.png" width="780" height="1600" decoding="async"
            alt="MedRecords medications screen: Lisinopril 10 mg daily with a refill date, and Metformin 500 mg twice daily."></div>
        </figure>
      </div>
    </div>
  </section>

  <section class="pf-sec pf-sec-alt" id="plans" aria-labelledby="plans-h">
    <div class="wrap">
      <h2 class="pf-h2" id="plans-h">Free, Max or Care</h2>
      <p class="pf-sub">Free isn't a trial. Max adds caregiver dose sharing, the long-term records and a yearly medical spending tracker. Care adds a daily care log your caregivers share.</p>
      <div class="plans">
        <div class="plan">
          <p class="plan-name">MedRecords <span class="pf-tag">Free</span></p>
          <p class="plan-price">$0<small>forever</small></p>
          <p class="plan-note">No card and no ads, ever.</p>
          <ul>
{free_list()}
          </ul>
          <a class="btn btn-ghost btn-lg js-free-cta" href="{APP}">Open MedRecords Free</a>
        </div>
        <div class="plan plan-top">
          <p class="plan-name">MedRecords <span class="pf-tag">Max</span></p>
          <p class="plan-price">{PRICE_MONTH}<small>a month</small></p>
          <p class="plan-note">or {PRICE_YEAR} a year. Cancel any time.</p>
          <ul>
            <li class="plus">Everything in Free</li>
{paid_list()}
          </ul>
          <a class="btn btn-primary btn-lg js-upgrade-cta" href="{BUY}">Get MedRecords Max</a>
          <p class="plan-fine">One key works on 3 devices. If you stop paying, your records stay visible, printable and exportable. Already using the app? You keep Max and Care for good.</p>
        </div>
        <div class="plan">
          <p class="plan-name">MedRecords <span class="pf-tag">Care</span></p>
          <p class="plan-price">{CARE_MONTH}<small>a month</small></p>
          <p class="plan-note">or {CARE_YEAR} a year. Cancel any time. Caregivers join free.</p>
          <ul>
            <li class="plus">Everything in Max</li>
{care_list()}
          </ul>
          <a class="btn btn-primary btn-lg js-care-cta" href="{BUY_CARE}">Get MedRecords Care</a>
          <a class="btn btn-ghost btn-lg" style="margin-top:.6rem" href="https://cleartrackapps.com/medical-records-demo/#/care" data-testid="link-care-demo">Try the Care demo</a>
          <p class="plan-fine">One key works on 3 devices. Have Max? Switch to Care from your purchase email and keep your key.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="pf-sec" aria-labelledby="clip-h">
    <div class="wrap">
      <h2 class="pf-h2" id="clip-h">See caregiver sharing in action</h2>
      <div class="clip">
        <div class="clip-vid"><video class="js-clip" muted loop playsinline preload="none" poster="../assets/medrecords-caregiver-clip.jpg?v=2" aria-label="Walkthrough on two phones: Carol shares Mom's doses, Dana taps Given on the link, and Carol's MedRecords shows Given by Dana."><source src="../assets/medrecords-caregiver-clip.mp4?v=2" type="video/mp4"></video></div>
        <div class="clip-copy">
          <p class="look-tag">MedRecords Max</p>
          <ol>
            <li>Text a caregiver a link to the medications you choose.</li>
            <li>They tap Given on their phone. No app or account needed.</li>
            <li>You see who gave each dose, and when.</li>
          </ol>
          <a class="pf-watch" href="caregiver-sharing/"><span class="pf-play" aria-hidden="true"></span>Watch the full walkthrough (1 min)</a>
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
            <span class="look-img top"><img src="../assets/medrecords-care-log.png" width="1200" height="900" alt="MedRecords Care Log for Linda, Mother, with heart failure and stroke shared with caregivers. Today: 2 meals eaten, PT 30 minutes, doing 7 out of 10, alert but quiet, bathing declined because she was tired. Entries logged by Dana." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-tag">Care</span><span class="look-title">A daily care log the whole family shares</span>
              <span class="look-copy" style="display:block">Meals, therapy, mood, awareness and what she declined, with who logged each one.</span>
              <a class="look-copy" style="display:block;margin-top:.5rem;font-weight:600;text-decoration:underline" href="https://cleartrackapps.com/medical-records-demo/#/care">Try the Care Log in the demo</a>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/medrecords-caregiver.png" width="692" height="519" alt="A caregiver's phone showing Amoxicillin 500 mg for Mom, due now, with Given and Skip buttons." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-tag">Max</span><span class="look-title">Share doses with a caregiver</span>
              <span class="look-copy" style="display:block">Text them a link. They tap Given on their phone, and you see who gave each dose.</span>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/medrecords-timeline.png" width="780" height="585" alt="A MedRecords timeline: a dizziness note flagged for Dr. James Ortiz, then the annual checkup." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-tag">Max</span><span class="look-title">Every visit and note, in one timeline</span>
              <span class="look-copy" style="display:block">Newest first, with notes flagged for the next appointment.</span>
            </span>
          </div>
        </li>
        <li>
          <div class="look">
            <span class="look-img top"><img src="../assets/medrecords-spending.png" width="1200" height="900" alt="MedRecords Medical Spending for the sample Jamie Rivera: $690 of a $1,500 deductible met with $810 to go, and $690 of a $4,000 out-of-pocket max." loading="lazy" decoding="async"></span>
            <span class="look-body">
              <span class="look-tag">Max</span><span class="look-title">See what's left on your deductible</span>
              <span class="look-copy" style="display:block">Track the year's medical costs and what's left in your HSA, FSA or HRA, with a warning when your FSA deadline is under 90 days away.</span>
              <a class="look-copy" style="display:block;margin-top:.5rem;font-weight:600;text-decoration:underline" href="https://cleartrackapps.com/medical-records-demo/#/spending">Try Medical Spending in the demo</a>
            </span>
          </div>
        </li>
      </ul>
      <p class="pf-sub" style="margin-top:1.25rem">Want a paper copy for the fridge too? <a href="../medication-tracker/" style="color:var(--accent-medical);font-weight:600">Print a free weekly medication chart &rarr;</a></p>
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
<script>
  // Play the walkthrough only while it's on screen; show controls instead for reduced motion.
  (function(){{
    var v = document.querySelector('.js-clip'); if (!v) return;
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) {{ v.controls = true; return; }}
    if (!('IntersectionObserver' in window)) {{ v.controls = true; return; }}
    new IntersectionObserver(function(es){{ es.forEach(function(e){{
      if (e.isIntersecting) {{ var p = v.play(); if (p && p.catch) p.catch(function(){{ v.controls = true; }}); }} else v.pause();
    }}); }}, {{ threshold: .35 }}).observe(v);
  }})();
</script>
<script src="../meta-pixel.js" defer></script>
<script>
(function () {{
  function track(name, params) {{ if (typeof window.ctTrack === 'function') window.ctTrack(name, params || {{}}); }}
  if (/(^|[?&])utm_medium=paid(&|$)/.test(location.search)) track('PaidLanding', {{ page: 'medrecords' }});
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    if (a.classList.contains('js-upgrade-cta')) track('CtaClick', {{ cta: 'medrecords-max' }});
    else if (a.classList.contains('js-care-cta')) track('CtaClick', {{ cta: 'medrecords-care' }});
    else if (a.classList.contains('js-free-cta')) track('CtaClick', {{ cta: 'medrecords-free' }});
  }});
}})();
</script>
{CF_BEACON}
</body>
</html>
'''

OUT_DIR.mkdir(exist_ok=True)
import chrome
PAGE = chrome.apply(PAGE, "../", "&copy; 2026 CleartrackApps. MedRecords&trade; is a trademark of CleartrackApps.")
(OUT_DIR / "index.html").write_text(PAGE, encoding="utf-8")
print(f"wrote {OUT_DIR / 'index.html'} ({len(PAGE)} bytes)")
