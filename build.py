#!/usr/bin/env python3
"""Generates index.html plus the /go/ click-tracking redirect pages for the
CleartrackApps storefront. Static output, no runtime deps."""
import pathlib, html, sys

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "index.html"
GO_DIR = ROOT / "go"

from ct_beacon import CF_BEACON
import checkout  # Lemon Squeezy or Stripe: see checkout.py

# --- Outbound click tracking -------------------------------------------------
# Every store link on the site points at /go/<slug>/ instead of straight at
# Etsy or Gumroad. Those tiny pages load the Cloudflare beacon, then forward the
# visitor on. Cloudflare has no event tracking, so this is what turns a buy-button
# click into something countable: each slug shows up as its own row under
# "Top pages" in the Cloudflare Web Analytics dashboard.
# To change where a button goes, edit the destination here and re-run build.py.
#
# Every paid app now checks out on Lemon Squeezy (Nov 2026), which opens the
# payment form directly, so there is no second product listing to skip.
# (The old Gumroad links carried ?wanted=true for that reason.)
GO_LINKS = {
    # "pawfolio" is the Pawfolio Complete checkout (Lemon Squeezy subscription,
    # monthly or yearly). Launched Oct 2, 2026; replaced the one-time Gumroad product.
    "pawfolio":                 ("secure checkout", checkout.dest("pawfolio")),
    "pawfolio-app":             ("Pawfolio", "https://cleartrackapps.com/pet-care-planner/?ref=site"),
    # The Etsy listing is deactivated (Sept 2026). Old pins and captions still
    # carry this link, so it now lands on the Pawfolio page rather than a dead
    # Etsy listing. Restore the listing URL here if a one-time Etsy licence returns.
    "pawfolio-etsy":            ("Pawfolio", "https://cleartrackapps.com/pawfolio/?ref=etsy-legacy"),
    # "medrecords-max" is the MedRecords Max checkout (Lemon Squeezy subscription,
    # monthly or yearly), launched Oct 15, 2026. "medrecords-app" opens MedRecords
    # Free; printed medication-tracker QR codes use it too.
    "medrecords-max":           ("secure checkout", checkout.dest("medrecords-max")),
    # MedRecords Care checkout (Care Monthly preselected; Care Yearly on the same page).
    "medrecords-care":          ("secure checkout", checkout.dest("medrecords-care")),
    "medrecords-app":           ("MedRecords", "https://cleartrackapps.com/medical-records-keeper/?ref=site"),
    # The one-time Gumroad product is archived (Oct 2026). Old links still
    # carry this address, so it lands on the MedRecords page.
    "medical-records":          ("MedRecords", "https://cleartrackapps.com/medrecords/?ref=gumroad-legacy"),
    # The MedRecords Etsy listing is deactivated (Oct 2026). Old pins and
    # captions may still carry this link, so it lands on the MedRecords page.
    "medical-records-etsy":     ("MedRecords", "https://cleartrackapps.com/medrecords/?ref=etsy-legacy"),
    # Budget Tracker: one-time $29.99 Lemon Squeezy product (Nov 2026). Replaces
    # the Etsy listing; old pins using /go/budget-tracker/ now land on checkout.
    "budget-tracker":           ("secure checkout", checkout.dest("budget-tracker")),
    # Puzzle Pig: one-time $19.99 Lemon Squeezy product with license keys
    # (5 devices), Nov 2026. Replaces the Gumroad product.
    "puzzle-pig":               ("secure checkout", checkout.dest("puzzle-pig")),
    # The Puzzle Pig Etsy listing is no longer offered (Nov 2026). Old pins and
    # captions still use /go/puzzle-pig-etsy/, so send them to site checkout.
    "puzzle-pig-etsy":          ("secure checkout", checkout.dest("puzzle-pig-etsy")),
    # Cosmetic Surgery Planner: one-time $36.99 Lemon Squeezy product with
    # license keys (3 devices), Nov 2026. Replaces the Etsy listing.
    "cosmetic-surgery-planner": ("secure checkout", checkout.dest("cosmetic-surgery-planner")),
    # Bootstraps: one-time $4.99 Lemon Squeezy product (Nov 2026).
    "bootstraps":               ("secure checkout", checkout.dest("bootstraps")),
    # The Etsy shop has no active listings (all deactivated Nov 2026). Old pins
    # and posts still use /go/etsy-shop/, so send them to the apps on the site.
    "etsy-shop":                ("the CleartrackApps store", "https://cleartrackapps.com/?ref=etsy-legacy#apps"),
    # Not a store link. This one is for the Instagram bio, so reel traffic lands on
    # the try-it-yourself demo instead of the storefront, and shows up as its own
    # row in Cloudflare separately from people who arrive via /pawfolio/.
    "pawfolio-demo":            ("the Pawfolio demo", "https://cleartrackapps.com/pet-care-planner-demo/?ref=reel"),
    # Pinterest pin links (Nov 2026). Each pin opens the app's demo, and each
    # slug shows up as its own row in Cloudflare.
    "bootstraps-demo":          ("the Bootstraps demo", "https://cleartrackapps.com/bootstraps-demo/?ref=pinterest"),
    "puzzle-pig-demo":          ("the Puzzle Pig demo", "https://cleartrackapps.com/puzzle-pig-demo/?ref=pinterest"),
    "cosmetic-surgery-planner-demo": ("the Cosmetic Surgery Planner demo", "https://cleartrackapps.com/beauty-planner-demo/?ref=pinterest"),
    # Pet Sitter Sheet Generator footer link and printed QR (Nov 2026). Its own
    # slug so visits from the generator show up as a separate Cloudflare row.
    "pawfolio-sitter-generator": ("Pawfolio", "https://cleartrackapps.com/pawfolio/?src=sitter-generator"),
    # Pinterest pin for the Pet Sitter Sheet Generator (Nov 2026). Pinterest rejects
    # the pplx.app address directly, so the pin links here and gets its own row.
    "sitter-sheet-pin": ("the pet sitter sheet builder", "https://cleartrackapps.com/pet-sitter-sheet-builder/"),
    # Link from the Pet Sitter Instructions page to the generator (Nov 2026), so
    # visits from that page show up as their own Cloudflare row.
    # Pinterest pin "Build Your Own Pet Sitter Sheet" (Dec 2026). Its own slug so its
    # visits count separately from the Nov 20 generator pin (/go/sitter-sheet-pin/).
    "sitter-builder-pin": ("the pet sitter sheet builder", "https://cleartrackapps.com/pet-sitter-sheet-builder/?utm_source=pinterest&utm_campaign=sitter-builder&src=pin"),
    "sitter-sheet-instructions": ("the pet sitter sheet builder", "https://cleartrackapps.com/pet-sitter-sheet-builder/?src=sitter-instructions"),
    # "Track these meds in Pawfolio Free" button at the top of the free pet medication
    # chart page (Dec 2026). Opens the free app; its own row in Cloudflare.
    "medchart-button": ("Pawfolio", "https://cleartrackapps.com/pet-care-planner/?ref=medchart"),
    # Pinterest test pins for the free pet medication chart (Dec 2026). Same chart
    # image, three different headlines; each pin gets its own row in Cloudflare.
    # A: "Free Printable Pet Medication Chart"  B: "Keep track of your pet's meds"
    # C: "Pet sitter giving meds?"
    "medchart-pin-a": ("the free pet medication chart", "https://cleartrackapps.com/pet-medication-chart/?utm_source=pinterest&utm_campaign=medchart&src=pin-a"),
    "medchart-pin-b": ("the free pet medication chart", "https://cleartrackapps.com/pet-medication-chart/?utm_source=pinterest&utm_campaign=medchart&src=pin-b"),
    "medchart-pin-c": ("the free pet medication chart", "https://cleartrackapps.com/pet-medication-chart/?utm_source=pinterest&utm_campaign=medchart&src=pin-c"),
    # Pinterest pin for Puzzle Pig in the Garden Patch look (Dec 2026). Goes to the
    # product page (demo + Buy button) and gets its own row in Cloudflare.
    "puzzlepig-pin": ("Puzzle Pig", "https://cleartrackapps.com/puzzle-pig-how-it-works/?utm_source=pinterest&utm_campaign=puzzlepig&src=pin"),
    # MedRecords dose-sharing pin (Dec 2026)
    "medrecords-pin": ("MedRecords", "https://cleartrackapps.com/medrecords/?utm_source=pinterest&utm_campaign=medrecords&src=pin"),
    # Puzzle Pig chore-chart pin in the Garden Patch look (Dec 2026)
    "puzzlepig-chore-pin": ("Puzzle Pig", "https://cleartrackapps.com/puzzle-pig-how-it-works/?utm_source=pinterest&utm_campaign=puzzlepig-chore&src=pin"),
    # Bootstraps 100 Envelope Challenge pin (Dec 2026). Goes to the product page.
    "bootstraps-pin": ("Bootstraps", "https://cleartrackapps.com/savings/?utm_source=pinterest&utm_campaign=bootstraps&src=pin"),
    # QR code and link on the free savings goal tracker printables (Dec 2026)
    "savings-printable": ("Bootstraps", "https://cleartrackapps.com/savings/?utm_source=printable&utm_campaign=bootstraps&src=pdf"),
    # QR code and link on the free chore chart printables for multiple kids (Dec 2026)
    "chore-chart-printable": ("Puzzle Pig", "https://cleartrackapps.com/puzzle-pig-how-it-works/?utm_source=printable&utm_campaign=puzzlepig-chore-chart&src=pdf"),
    # MedRecords Medical Spending pin: "Money left in your FSA?" (Dec 2026). Its own
    # slug so clicks from this pin show up as a separate Cloudflare row.
    "medrecords-fsa-pin": ("MedRecords", "https://cleartrackapps.com/medrecords/?utm_source=pinterest&utm_campaign=medrecords-spending&src=fsa-pin"),
    # Bootstraps 52-Week Challenge pin (Dec 2026). Goes to the product page and
    # gets its own row in Cloudflare, separate from the earlier Bootstraps pin.
    "bootstraps-52week-pin": ("Bootstraps", "https://cleartrackapps.com/savings/?utm_source=pinterest&utm_campaign=bootstraps-52week&src=pin"),
    # Free chore chart for multiple kids pin (Dec 2026). Goes to the free page,
    # which hands off to Puzzle Pig.
    "chore-chart-pin": ("the free chore chart for multiple kids", "https://cleartrackapps.com/chore-chart-for-multiple-kids/?utm_source=pinterest&utm_campaign=chore-chart&src=pin"),
}


def go(slug):
    """Tracked link for a store destination."""
    assert slug in GO_LINKS, f"unknown go slug: {slug}"
    return f"https://cleartrackapps.com/go/{slug}/"

ICONS = {
    # each 24x24, stroke currentColor
    "pawfolio": '<circle cx="7" cy="8" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="17" cy="8" r="2"/><path d="M12 11c-3 0-5.5 2.4-5.5 5 0 1.7 1.4 2.6 3 2.2 1.7-.4 3.3-.4 5 0 1.6.4 3-.5 3-2.2 0-2.6-2.5-5-5.5-5Z"/>',
    "medical": '<path d="M8 4.5H6.5A1.5 1.5 0 0 0 5 6v13a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 19V6a1.5 1.5 0 0 0-1.5-1.5H16"/><rect x="8" y="2.8" width="8" height="3.4" rx="1.2"/><path d="M12 10.5v5M9.5 13h5"/>',
    "budget": '<path d="M4 18V7M9 18v-6M14 18v-9M19 18V5"/><path d="M3 21h18"/>',
    "puzzlepig": '<path d="M5 11.5c0-3 3.1-5.5 7-5.5 1.4 0 2.7.3 3.8.8L18 5v3.2c.8.8 1.4 1.8 1.6 2.8H21v3h-1.6c-.4 1.3-1.3 2.4-2.4 3.1V20h-2.5v-1.3c-.8.2-1.6.3-2.5.3s-1.7-.1-2.5-.3V20H7v-2.4c-1.3-1.1-2-2.6-2-4.1Z"/><path d="M5 12H3.5"/><path d="M10.5 8.6h3"/><circle cx="16" cy="11" r=".6" fill="currentColor"/>',
    "bootstraps": '<g transform="translate(.4 .4) scale(.045)" stroke-width="36"><rect x="28" y="30" width="236" height="78" rx="18"/><path d="M40 108V384"/><path d="M244 108V176c0 36 20 64 56 78 62 8 120 10 156 44 26 24 34 52 34 86"/><path d="M214 150h56M218 206l52-10M246 262l40-30"/><path d="M40 300h26a50 50 0 0 1 50 50v34"/><path d="M352 266c-22 34-28 76-24 118"/><path d="M40 384H490"/><path d="M34 384v52a20 20 0 0 0 20 20h84a20 20 0 0 0 20-20v-52"/><path d="M232 384v52a20 20 0 0 0 20 20h218a20 20 0 0 0 20-20v-52"/></g>',
    "beauty": '<path d="M12 3.5c2.5 3 4.5 5.2 4.5 8a4.5 4.5 0 0 1-9 0c0-2.8 2-5 4.5-8Z"/><path d="M12 21v-3.5"/>',
}

APPS = [
    dict(
        slug="pawfolio", key="pawfolio", name="Pawfolio",
        who="Every vet detail for every pet, in one place. Free, with no ads.",
        blurb="Pawfolio keeps your pet's whole life on your phone \u2014 vet visits, medications, vaccine dates, weight, and receipts. Add as many pets as you like, from one dog to a full household of animals. When you travel, text the sitter one care sheet with tap-to-call vet numbers instead of a rushed string of messages. You can print it too.",
        points=["Unlimited pets, medications and dose reminders &mdash; free", "Printable pet-sitter sheet with tap-to-call vet numbers &mdash; free", "Vet visits, vaccines, expenses and sitter dose sharing &mdash; Pawfolio Complete"],
        features=[
            "Unlimited pets, each with its own profile &mdash; free",
            "Medications, dose reminders and dose tracking &mdash; free",
            "Printable pet-sitter sheet with tap-to-call vet numbers &mdash; free",
            "Vet visits, vaccination due dates and weight tracking &mdash; in Pawfolio Complete",
            "Expense history, document vault and sharing doses with a sitter &mdash; in Pawfolio Complete",
        ],
        price="Free", price_note="(Pawfolio Complete $4.99/mo or $29.99/yr)", audience="Pet owners",
        primary=("Open Pawfolio Free", go("pawfolio-app")),
        secondary=("See what Pawfolio Complete adds", "./pawfolio/"),
        demo="https://cleartrackapps.com/pet-care-planner-demo/",
        # Optional: a dedicated single-product page. When set, the card heading
        # links to it and a text link appears under the buttons. Without this,
        # /pawfolio/ is an orphan page — nothing on the site points at it, so
        # search engines never find it and homepage visitors can't reach it.
        # The other four apps simply omit the field until they have pages too.
        page="./pawfolio/",
        page_label="See the full Pawfolio page",
        tag="Pet care",
    ),
    dict(
        slug="medical-records", key="medical", name="MedRecords",
        who="Medications, doctors and visits for the whole family. Free, with no ads.",
        blurb="MedRecords keeps what a doctor's office asks for in one private place on your phone: medications and doses, doctors, appointments, pharmacies and insurance cards. Track up to six family members, print a clean summary for the next visit, and never see an ad. MedRecords Max adds room for as many family members as you need, caregiver dose sharing, medical records, vitals, a timeline and visit notes.",
        points=["Up to 6 family members, medications and dose reminders &mdash; free", "Doctors, appointments and insurance cards, with no ads &mdash; free", "Caregiver dose sharing and records &mdash; Max. A shared daily care log &mdash; Care"],
        features=[
            "Up to 6 family members, each with their own records &mdash; free",
            "Medications, dose reminders and dose history &mdash; free",
            "Doctors, pharmacies, appointments and insurance cards &mdash; free",
            "As many family members as you need &mdash; in MedRecords Max",
            "Share doses with a caregiver &mdash; in MedRecords Max",
            "Medical records, vitals, timeline and visit notes &mdash; in MedRecords Max",
        ],
        price="Free", price_note='<span class="nowrap">(Max $4.99/mo or $29.99/yr,</span> <span class="nowrap">Care $7.99/mo or $49.99/yr)</span>', audience="Families &amp; caregivers",
        primary=("Open MedRecords Free", go("medrecords-app")),
        secondary=("See what Max and Care add", "./medrecords/"),
        demo="https://cleartrackapps.com/medical-records-demo/",
        page="./medrecords/",
        page_label="See the full MedRecords page",
        tag="Family health",
    ),
    dict(
        slug="budget-tracker", key="budget", name="Budget Tracker",
        who="A full budget with no bank login and no monthly fee.",
        blurb="A full personal budget without a bank login or a monthly fee. Log income, bills, and spending by category, then watch savings goals and debt payoff move month to month. Already have statements? Import a CSV or OFX file from your bank instead of typing everything in.",
        points=["Income, bills and spending by category", "Savings goals and a debt payoff plan", "Import bank statements (CSV / OFX)"],
        features=[
            "Income, bills, and spending organised by category",
            "Savings goals and a debt payoff plan",
            "Net worth view and monthly reports",
            "Bank statement import (CSV / OFX)",
            "Bill tracker so nothing slips past a due date",
        ],
        price="$29.99", price_note='one-time <span class="nowrap">(plus VAT in the UK &amp; EU)</span>', audience="Anyone budgeting",
        primary=("Buy now \u2014 $29.99", go("budget-tracker")),
        secondary=None,
        demo="https://cleartrackapps.com/budget-tracker-demo/",
        page="./budget/",
        page_label="See the full Budget Tracker page",
        tag="Money",
    ),
    dict(
        slug="puzzle-pig", key="puzzlepig", name="Puzzle Pig",
        who="Kids earn, save and give, and watch a goal photo appear.",
        blurb="Kids do chores, earn money, and split it between Save, Spend, and Give jars. The thing they're saving for sits behind a hidden photo that reveals itself piece by piece as the jar fills, which is what keeps them checking in. Parents get a PIN-protected dashboard, and phones can sync between parent and child.",
        points=["Chore chart kids tick off themselves", "Save / Spend / Give jars, with a goal photo that reveals itself", "PIN-protected parent dashboard and phone sync"],
        features=[
            "Chore chart kids can tick off themselves",
            "Save / Spend / Give jars for every payout",
            "Goal photo that reveals itself as savings grow",
            "PIN-protected parent dashboard",
            "Parent and child phone sync",
        ],
        price="$19.99", price_note='one-time <span class="nowrap">(plus VAT in the UK &amp; EU)</span>', audience="Parents of kids",
        primary=("Buy now \u2014 $19.99", go("puzzle-pig")),
        secondary=None,
        page="./puzzle-pig-how-it-works/",
        page_label="See how Puzzle Pig works",
        demo="https://cleartrackapps.com/puzzle-pig-demo/",
        tag="Kids &amp; chores",
    ),
    dict(
        slug="bootstraps", key="bootstraps", name="Bootstraps",
        who="Stomp out savings goals one box at a time.",
        blurb="Pick a goal, and Bootstraps turns it into a grid of boxes. Each time you set money aside, you stomp boxes until the whole grid is filled. Plan it around your paychecks, label every deposit, record money you had to take out, and print the grid for the fridge. It stays on your phone, with no bank login.",
        points=["Savings goals as grids you fill in box by box", "Paycheck plans that show what to set aside each payday", "Labels for every deposit and withdrawal, plus a printable grid"],
        features=[
            "Savings goals turned into grids you fill in box by box",
            "Paycheck plans that show what to set aside each payday",
            "Labels for every deposit, like Paycheck or Birthday money",
            "Record money you take out, and the boxes un-stomp to match",
            "Printable grid and a tax refund checklist",
        ],
        price="$4.99", price_note='one-time <span class="nowrap">(plus VAT in the UK &amp; EU)</span>', audience="Anyone saving up",
        primary=("Buy now \u2014 $4.99", go("bootstraps")),
        secondary=None,
        demo="https://cleartrackapps.com/bootstraps-demo/",
        page="./savings/",
        page_label="See the full Bootstraps page",
        tag="Savings goals",
    ),
    dict(
        slug="cosmetic-surgery-planner", key="beauty", name="Cosmetic Surgery Planner",
        who="Plan the real cost and save toward it, privately.",
        blurb="Plan the whole thing before you book: estimate the real cost, compare physicians, and save toward the total week by week. Twelve sections cover deposits, payments, travel, recovery notes, and a private photo log. It stays on your phone, so nothing about it lives in someone else's account.",
        points=["Cost estimator for surgeon, facility and extras", "Weekly savings tracker with streaks", "Physician notes, travel, recovery and a private photo log"],
        features=[
            "Cost estimator covering surgeon, facility, and extras",
            "Savings tracker with weekly streaks",
            "Physician selection notes and comparisons",
            "Travel and recovery planning",
            "Receipts and a private photo log across 12 sections",
        ],
        price="$36.99", price_note='one-time <span class="nowrap">(plus VAT in the UK &amp; EU)</span>', audience="Planning a procedure",
        primary=("Buy now \u2014 $36.99", go("cosmetic-surgery-planner")),
        secondary=None,
        demo="https://cleartrackapps.com/beauty-planner-demo/",
        page="./cosmetic-surgery-planner/",
        page_label="See the full Cosmetic Surgery Planner page",
        tag="Planning",
    ),
]

FAQ = [
    ("Is this an app from the App Store or Google Play?",
     "No \u2014 and that's on purpose. You get a link (or a file) that opens in your phone's browser. Tap <strong>Add to Home Screen</strong> and it sits next to your other apps with its own icon, opens full screen, and works with no signal."),
    ("Do I need to create an account or sign in?",
     "No account, no password, no email verification. Open it and start using it."),
    ("Does my data leave my device?",
     "Your records stay on the device you typed them on. There's no cloud sync and no analytics collecting what you enter, which is why these apps work with no signal. If you switch on phone reminders, or share doses or a care log with a sitter or caregiver, only what you share is sent, such as the medication name and the time."),
    ("Does it work on iPhone and Android?",
     "Yes \u2014 both, plus tablets and computers. Anything with a modern browser (Safari, Chrome, Edge, Firefox) works."),
    ("Is there a subscription?",
     "Pawfolio and MedRecords are free to use, each with an optional upgrade. Pawfolio Complete ($4.99 a "
     "month or $29.99 a year) adds vet visit history, vaccination dates, weights, expenses, the document "
     "vault and sharing doses with a sitter. MedRecords Max ($4.99 a month or $29.99 a year) adds caregiver "
     "dose sharing, medical records, vitals, a timeline and visit notes, and MedRecords Care ($7.99 a month "
     "or $49.99 a year) adds a daily care log caregivers share. You are never pushed into an upgrade, and if "
     "you cancel your records stay readable, printable and exportable. The other four apps are pay-once: "
     "you buy it and it's yours to keep, with no renewals and no price creep."),
    ("What if I buy it and it isn't right for me?",
     'Email <a href="mailto:cleartrackapps@gmail.com">cleartrackapps@gmail.com</a> within 30 days and you get your money back in full. No forms, no questions, no explanation needed. You can also try any app free before you buy \u2014 every one has a full demo with no email required.'),
    ("Can I get help if I get stuck?",
     'Yes. Email <a href="mailto:cleartrackapps@gmail.com">cleartrackapps@gmail.com</a> and Shauna will help you get set up. Every purchase also includes a short getting-started guide.'),
]

STEPS = [
    ("1", "Get it", "Pawfolio and MedRecords are free. The others are one quick checkout, and your link arrives right away."),
    ("2", "Open it on your phone", "It opens in your phone's browser. Nothing to install, no sign-up."),
    ("3", "Add to Home Screen", "From your browser's Share menu. Now it has its own icon, like any app."),
    ("4", "Use it, even offline", "Your information stays on your device and works with no signal."),
]

# Free printables: the four lead-in pages, shown as picture tiles.
FREEBIES = [
    dict(href="./medication-tracker/", img="./medication-tracker/chart-preview.png",
         title="Medication tracker", copy="A weekly dose log for you, your kids or an aging parent."),
    dict(href="./pet-medication-chart/", img="./pet-medication-chart/chart-preview.png",
         title="Pet medication chart", copy="Every dose for every pet, with times you can check off."),
    dict(href="./pet-sitter-instructions/", img="./pet-sitter-instructions/example-sheet.png",
         title="Pet sitter sheet", copy="Feeding, meds, vet numbers and house notes on one page."),
    dict(href="./pet-sitter-intake-form/", img="./pet-sitter-intake-form/example-sheet.png",
         title="Sitter intake form", copy="For pet sitters: a client form with your business name at the top."),
    dict(href="./savings-goal-tracker-printable/", img="./savings-goal-tracker-printable/emergency-fund-savings-tracker-preview.png",
         title="Savings goal tracker", copy="Color in a box each time you save and watch your goal fill up."),
    dict(href="./chore-chart-for-multiple-kids/", img="./chore-chart-for-multiple-kids/chore-chart-example-preview.png",
         title="Chore chart for multiple kids", copy="A weekly chart for 2, 3 or 4 kids, with what each chore pays."),
]

# Shauna's own logo, processed by make_logo.py into a transparent PNG plus a
# light-wordmark variant for the dark theme. Both are shipped; CSS shows one.
# Shauna's own logo, processed by make_logo.py into a transparent PNG plus a
# light-wordmark variant for the dark theme. Both are shipped; CSS shows one.
def logo(cls):
    return (f'<span class="lockup {cls}">'
            f'<img class="logo logo-on-light" src="./assets/logo.png?v=2" width="720" height="289" '
            f'alt="Cleartrack Apps" decoding="async">'
            f'<img class="logo logo-on-dark" src="./assets/logo-dark.png?v=2" width="720" height="289" '
            f'alt="" aria-hidden="true" decoding="async">'
            f'</span>')


LOGO = logo('logo-head')
LOGO_FOOT = logo('logo-foot')


def icon(key):
    return (f'<svg class="app-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
            f'focusable="false">{ICONS[key]}</svg>')


def cost_compare(c):
    """Optional two-row cost comparison. Only rendered for apps that define one."""
    if not c:
        return ""
    them_l, them_v = c["them"]
    us_l, us_v = c["us"]
    return f'''
      <div class="cost-compare">
        <p class="cc-head">{c['head']}</p>
        <ul class="cc-rows">
          <li><span class="cc-label">{them_l}</span> <span class="cc-val">{them_v}</span></li>
          <li class="cc-us"><span class="cc-label">{us_l}</span> <span class="cc-val">{us_v}</span></li>
        </ul>
        <p class="cc-note">{c['note']}</p>
      </div>'''


def card(a, i):
    feats = "\n".join(f"        <li>{f}</li>" for f in a["points"])
    # A dedicated page gets two links: the heading (a linked heading is a strong
    # signal to search engines about what that page covers) and a quiet text
    # link under the buttons. Deliberately not a fourth button — three already
    # ask a lot of one card, and a fourth would compete with Buy.
    page = a.get("page")
    title = a["name"] if not page else f'<a href="{page}">{a["name"]}</a>'
    more = "" if not page else (
        f'\n      <p class="card-alt"><a href="{page}">{a["page_label"]} &rarr;</a></p>')
    sec = ""
    if a["secondary"]:
        label, url = a["secondary"]
        sec = (f'\n      <p class="card-alt"><a href="{url}" target="_blank" rel="noopener noreferrer">'
               f'{label}<span class="sr-only"> ({a["name"]}{" on Etsy" if "etsy" in url else ""})</span></a></p>')
    plabel, purl = a["primary"]
    return f'''    <article class="card" id="{a['slug']}" style="--accent: var(--accent-{a['key']}); --accent-soft: var(--accent-{a['key']}-soft);">
      <header class="card-head">
        <span class="card-icon{' card-icon-img' if a.get('img') else ''}">{icon(a['key']) if not a.get('img') else f'<img src="{a["img"]}" width="44" height="44" alt="" decoding="async">'}</span>
        <div>
          <h3 class="card-title">{title}</h3>
          <p class="card-tag">{a['tag']}</p>
        </div>
      </header>
      <p class="card-who">{a['who']}</p>
      <ul class="card-features">
{feats}
      </ul>
      <p class="card-price"><span class="price">{a['price']}</span> <span class="price-note">{a.get('price_note', 'one-time')}</span></p>
      <div class="card-actions">
        <a class="btn btn-primary" href="{purl}" target="_blank" rel="noopener noreferrer">{plabel}</a>
        <a class="btn btn-ghost" href="{a['demo']}" target="_blank" rel="noopener noreferrer">Try the free demo</a>
      </div>{more}{sec}
    </article>'''


cards = "\n\n".join(card(a, i) for i, a in enumerate(APPS))
steps = "\n".join(
    f'''      <li class="step">
        <span class="step-num" aria-hidden="true">{n}</span>
        <h3 class="step-title">{t}</h3>
        <p class="step-copy">{c}</p>
      </li>''' for n, t, c in STEPS)
freebies = "\n".join(
    f'''        <li>
          <a class="free-tile" href="{f['href']}">
            <span class="free-thumb"><img src="{f['img']}" alt="" loading="lazy" decoding="async"></span>
            <span class="free-title">{f['title']} <span aria-hidden="true">&rarr;</span></span>
            <span class="free-copy">{f['copy']}</span>
          </a>
        </li>''' for f in FREEBIES)
faq = "\n".join(
    f'''      <details class="faq-item">
        <summary><span>{q}</span><svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary>
        <p>{a}</p>
      </details>''' for i, (q, a) in enumerate(FAQ))

# QR tiles: a desktop visitor points their phone camera at a code and the demo
# opens on the phone, where the app actually lives. Hidden on narrow screens --
# you cannot scan the screen you are holding, and phone visitors already have a
# "Try the demo" button on every card.
qr_tiles = "\n".join(
    f'''        <li class="qr-tile">
          <img class="qr-img" src="./assets/qr-{a['slug']}.png" width="148" height="148" loading="lazy"
               alt="QR code that opens the {html.unescape(a['name'])} demo">
          <p class="qr-name">{a['name']}</p>
          <a class="qr-link" href="{a['demo']}">Open the demo</a>
        </li>''' for a in APPS)

DESC = ("Private phone apps for pet records, family medications, budgets and kids' chores. Pawfolio and MedRecords are free to use, with optional paid upgrades.")

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="OoYXKcYYsrCzi990k06u1eoWpMxFOF3ZSRk2TqRvpII">
<title>CleartrackApps \u2013 Offline Apps for Pet &amp; Family Records</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#f5f6f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#15181e" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CleartrackApps">
<link rel="canonical" href="https://cleartrackapps.com/">
<meta property="og:url" content="https://cleartrackapps.com/">
<meta property="og:title" content="CleartrackApps \u2014 Simple offline apps for real life admin">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://cleartrackapps.com/assets/og-image.png?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CleartrackApps \u2014 six simple offline apps for pets, health, money, kids and planning.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="CleartrackApps \u2014 Simple offline apps for real life admin">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://cleartrackapps.com/assets/og-image.png?v=2">
<link rel="icon" href="./assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="./assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="./assets/favicon-180.png" sizes="180x180">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600&display=swap">
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=zodiak@700&display=swap">
<link rel="stylesheet" href="./base.css?v=20261014g">
<link rel="stylesheet" href="./style.css?v=20261105a">
</head>
<body>
<a class="skip" href="#apps">Skip to the apps</a>

<header class="site-head"></header>

<main id="top">

  <section class="hero">
    <div class="wrap hero-inner">
      <p class="eyebrow">Made in Granbury, Texas by Shauna</p>
      <h1>Small apps that quietly keep your life in order &mdash; right on your phone.</h1>
      <p class="lede">Simple planners for pets, family health, money, kids and big plans. They work offline and keep your information on your device. No app store, no account. Pawfolio and MedRecords are free.</p>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="#apps">See the apps</a>
        <a class="btn btn-ghost btn-lg" href="#free">Free printables</a>
      </div>
      <ul class="promises">
        <li>Works offline</li>
        <li>No account</li>
        <li>Your data stays on your device</li>
        <li>30-day money-back guarantee</li>
      </ul>
    </div>
  </section>

  <section class="apps" id="apps" aria-labelledby="apps-h">
    <div class="wrap">
      <h2 id="apps-h" class="sec-title">The apps</h2>
      <p class="sec-sub">Pawfolio and MedRecords are free to use. Try any demo free, no email needed. Paid apps have a 30-day money-back guarantee.</p>
      <div class="card-grid">

{cards}

      </div>
    </div>
  </section>

  <section class="free" id="free" aria-labelledby="free-h">
    <div class="wrap">
      <h2 id="free-h" class="sec-title">Free printables</h2>
      <p class="sec-sub">Print them, fill them in on screen, or open them in a spreadsheet. No sign-up.</p>
      <ul class="free-grid">
{freebies}
      </ul>
    </div>
  </section>

  <section class="how" id="how" aria-labelledby="how-h">
    <div class="wrap">
      <h2 id="how-h" class="sec-title">How it works</h2>
      <p class="sec-sub">From link to app on your home screen in about two minutes.</p>
      <ol class="steps">
{steps}
      </ol>
    </div>
  </section>

  <section class="scan" id="scan" aria-labelledby="scan-h">
    <div class="wrap">
      <h2 id="scan-h" class="sec-title">Try one on your phone</h2>
      <p class="sec-sub">Point your phone camera at a code to open the free demo.</p>
      <ul class="qr-grid">
{qr_tiles}
      </ul>
    </div>
  </section>

  <section class="faq" id="faq" aria-labelledby="faq-h">
    <div class="wrap faq-wrap">
      <h2 id="faq-h" class="sec-title">Questions</h2>
      <div class="faq-list">
{faq}
      </div>
    </div>
  </section>

</main>

<footer class="site-foot"></footer>

<script src="./app.js?v=20261014g" defer></script>
{CF_BEACON}
</body>
</html>
'''

import chrome
HTML = chrome.apply(HTML, "./", "&copy; 2026 CleartrackApps. Pawfolio&trade; and Puzzle Pig&trade; are trademarks of CleartrackApps.", toggle=True)
# index.html has hand edits this file doesn't know about: --go rebuilds only ./go/.
if "--go" not in sys.argv:
    OUT.write_text(HTML, encoding="utf-8")
    print(f"wrote {OUT} ({len(HTML)} bytes)")


# --- /go/ click-tracking redirect pages --------------------------------------
# Each page: loads the Cloudflare beacon, waits for it to actually report, then
# replaces itself with the store URL (no back-button trap). A meta refresh and a
# plain link cover no-JS and slow-network cases.
#
# The redirect is chained off the beacon's own load event rather than a blind
# timeout. A fixed short delay races the beacon: fire too early and the click is
# never counted, which is the one thing these pages exist to do. Waiting on load
# (then 350ms to let it send) means a counted click is the normal path, an
# error listener covers a blocked beacon, and a 2.2s safety net means nobody is
# ever stranded here.
GO_TEMPLATE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Opening {store}\u2026 \u2014 CleartrackApps</title>
<link rel="canonical" href="{dest}">
<meta http-equiv="refresh" content="3; url={dest}">
<style>
  :root {{ color-scheme: light dark; }}
  body {{ margin:0; min-height:100vh; display:grid; place-items:center;
         font:500 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
         background:#faf9f7; color:#484854; text-align:center; padding:24px; }}
  .wrap {{ max-width:22rem; }}
  .mark {{ font-weight:700; letter-spacing:-.01em; font-size:1.1rem; margin:0 0 1.25rem; }}
  .mark b {{ color:#F06C24; font-weight:700; }}
  .spin {{ width:30px; height:30px; margin:0 auto 1rem; border-radius:50%;
          border:3px solid rgba(72,72,84,.18); border-top-color:#F06C24;
          animation:sp .7s linear infinite; }}
  @keyframes sp {{ to {{ transform:rotate(360deg); }} }}
  p {{ margin:.4rem 0; }}
  .fine {{ font-size:.85rem; opacity:.65; }}
  a {{ color:#F06C24; }}
  @media (prefers-color-scheme: dark) {{
    body {{ background:#17171c; color:#e7e6ea; }}
  }}
  @media (prefers-reduced-motion: reduce) {{ .spin {{ animation:none; }} }}
</style>
</head>
<body>
  <div class="wrap">
    <p class="mark">cleartrack<b>apps</b></p>
    <div class="spin" aria-hidden="true"></div>
    <p role="status">Taking you to {store}\u2026</p>
    <p class="fine">Not moving? <a href="{dest}">Continue to {store}</a></p>
  </div>
{beacon}
<script>
  (function () {{
    var target = {dest_js};
    var sent = false;
    function go() {{ if (sent) return; sent = true; window.location.replace(target); }}
    var beacon = document.getElementById("cf-beacon");
    if (beacon) {{
      // Redirect once the analytics beacon has loaded and had a moment to report.
      beacon.addEventListener("load", function () {{ setTimeout(go, 350); }});
      // If the beacon is blocked or fails, don't make the buyer wait.
      beacon.addEventListener("error", go);
    }} else {{
      // Opted-out device (see /dont-count-me/): nothing to wait for.
      go();
    }}
    // Safety net so nobody is ever stranded on this page.
    setTimeout(go, 2200);
  }})();
</script>
</body>
</html>
'''

import json as _json

# Stripe only: one Payment Link sells one plan, so subscriptions get a page with
# a button for each plan instead of an automatic redirect.
def plan_page(title, options):
    page = GO_TEMPLATE.format(store="secure checkout", dest="", dest_js='""', beacon=CF_BEACON)
    css = ("  .plan { display:block; margin:.7rem 0; padding:.9rem 1.2rem; border-radius:12px; background:#B84A0E; color:#fff; text-decoration:none; font-weight:600; }\n"
           "  .plan + .plan { background:none; color:inherit; box-shadow:inset 0 0 0 1.5px currentColor; }\n</style>")
    buttons = "".join(f'    <a class="plan" href="{html.escape(url, quote=True)}">{label}: {price}</a>\n' for price, label, url in options)
    top, rest = page.split('<link rel="canonical"', 1)
    top = top.replace("Opening secure checkout\u2026", html.escape(title))
    rest = rest[rest.index("<style>"):].replace("</style>", css, 1)
    head, body = rest.split('    <div class="spin"', 1)
    beacon = body[body.index("  </div>\n" + CF_BEACON):]
    beacon = beacon[:beacon.index("<script>\n  (function () {\n    var target")]
    return (top + head + f'    <h1 style="font-size:1.3rem;margin:0 0 .4rem">{html.escape(title)}</h1>\n'
            "    <p>Pick a plan. Cancel any time.</p>\n" + buttons
            + '    <p class="fine">Secure checkout by Stripe. Tax is added where it applies.</p>\n' + beacon + "</body>\n</html>\n")

GO_DIR.mkdir(exist_ok=True)
for slug, (store, dest) in GO_LINKS.items():
    page = GO_TEMPLATE.format(
        store=html.escape(store),
        dest=html.escape(dest, quote=True),
        dest_js=_json.dumps(dest),
        beacon=CF_BEACON,
    )
    options = checkout.plans(slug) if slug in checkout.CHECKOUTS else None
    if options:
        page = plan_page(*options)
    d = GO_DIR / slug
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page, encoding="utf-8")
print(f"wrote {len(GO_LINKS)} redirect pages under {GO_DIR}")
