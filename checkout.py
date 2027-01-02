#!/usr/bin/env python3
"""The one switch between Lemon Squeezy and Stripe checkout.

checkout.json holds the switch ("provider") and the Stripe ids. It starts on
Lemon Squeezy. Stripe can't be turned on until every live id is filled in:
each builder imports this file, and it stops before anything is written.

  python3 checkout.py               say what the switch is set to and what's missing
  python3 checkout.py --apply       rebuild every page that links to checkout
  python3 checkout.py --sql live    print the product map for the key server
  python3 checkout.py --sql sandbox

Editing checkout.json alone changes nothing on the site. The pages change only
after --apply and a merge. To go back: "provider": "lemonsqueezy", --apply, merge.
Only ids and public links belong in checkout.json, never keys or secrets.
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
LS = "https://cleartrackapps.lemonsqueezy.com/checkout/buy/"

# name: (app on the key server, Lemon Squeezy variant the apps know, plan, price)
OFFERS = {
    "budget-tracker":           ("budget-tracker", 2373447, None, "$29.99 once"),
    "bootstraps":               ("bootstraps", 2334564, None, "$4.99 once"),
    "puzzle-pig":               ("puzzle-pig", 2373755, None, "$19.99 once"),
    "cosmetic-surgery-planner": ("cosmetic-surgery-planner", 2373762, None, "$36.99 once"),
    "pawfolio-monthly":         ("pawfolio-complete", 2194172, "Monthly", "$4.99 a month"),
    "pawfolio-yearly":          ("pawfolio-complete", 2194165, "Yearly", "$29.99 a year"),
    "max-monthly":              ("medrecords-max", 2245597, "Max Monthly", "$4.99 a month"),
    "max-yearly":               ("medrecords-max", 2245586, "Max Yearly", "$29.99 a year"),
    "care-monthly":             ("medrecords-max", 2245604, "Care Monthly", "$7.99 a month"),
    "care-yearly":              ("medrecords-max", 2315392, "Care Yearly", "$49.99 a year"),
}

# go page: (Lemon Squeezy checkout, Stripe offers). One Stripe Payment Link holds
# one plan, so a page with two offers becomes a small "pick a plan" page.
CHECKOUTS = {
    "pawfolio":                 (LS + "7c9c2303-cea0-4a31-9526-138981e4d0df", ["pawfolio-yearly", "pawfolio-monthly"]),
    "medrecords-max":           (LS + "ac094b3b-9ed8-4571-a7d7-a538aff71666", ["max-yearly", "max-monthly"]),
    "medrecords-care":          (LS + "aed5235d-4f96-402a-b722-29dbd1dc6c53", ["care-monthly", "care-yearly"]),
    "budget-tracker":           (LS + "1848a045-1796-469e-b94f-9794ce67aeb0", ["budget-tracker"]),
    "puzzle-pig":               (LS + "36bed46c-39ae-42e7-ae4a-8b67824589f8", ["puzzle-pig"]),
    "puzzle-pig-etsy":          (LS + "36bed46c-39ae-42e7-ae4a-8b67824589f8", ["puzzle-pig"]),
    "cosmetic-surgery-planner": (LS + "e232c3b3-cbca-4522-b41c-00c064ebc46b", ["cosmetic-surgery-planner"]),
    "bootstraps":               (LS + "44efa96d-0b90-42a8-be25-29916f6e095e", ["bootstraps"]),
}
PLAN_TITLES = {"pawfolio": "Pawfolio Complete", "medrecords-max": "MedRecords Max", "medrecords-care": "MedRecords Care"}

ID = {
    "product": r"prod_[A-Za-z0-9]{8,}",
    "price": r"price_[A-Za-z0-9]{8,}",
}
LINK = {"live": r"https://buy\.stripe\.com/(?!test_)[A-Za-z0-9]{8,}", "sandbox": r"https://buy\.stripe\.com/test_[A-Za-z0-9]{8,}"}


def problems(cfg, mode):
    """Everything that stops this mode from being used. Empty list = complete."""
    out, seen = [], {}
    block = (cfg.get("stripe") or {}).get(mode) or {}
    for name in OFFERS:
        row = block.get(name) or {}
        for field, pattern in {**ID, "link": LINK[mode]}.items():
            v = row.get(field)
            if not v:
                out.append(f"{mode} {name}: {field} is missing")
            elif not isinstance(v, str) or not re.fullmatch(pattern, v):
                out.append(f"{mode} {name}: {field} doesn't look right")
            elif v in seen:
                out.append(f"{mode} {name}: {field} is the same as {seen[v]}")
            else:
                seen[v] = name
    out += [f"{mode} {name}: unknown offer" for name in block if name not in OFFERS]
    return out


def load(path=ROOT / "checkout.json"):
    text = path.read_text(encoding="utf-8")
    if re.search(r"(sk|rk|pk)_(live|test)_|whsec_", text):
        sys.exit("STOP: checkout.json has a Stripe key or secret in it. Take it out, don't commit it, and replace that key in Stripe.")
    cfg = json.loads(text)
    if cfg.get("provider") not in ("lemonsqueezy", "stripe"):
        sys.exit('STOP: "provider" in checkout.json must be "lemonsqueezy" or "stripe".')
    if cfg["provider"] == "stripe":
        bad = problems(cfg, "live")
        if bad:
            sys.exit("STOP: Stripe can't be turned on yet. Nothing was changed.\n  " + "\n  ".join(bad))
    return cfg


CFG = load()
STRIPE = CFG["provider"] == "stripe"


def link(offer):
    return CFG["stripe"]["live"][offer]["link"]


def dest(slug):
    """Where a /go/ checkout page sends the buyer."""
    ls, offers = CHECKOUTS[slug]
    return link(offers[0]) if STRIPE else ls


def plans(slug):
    """Plan choices for a go page, or None when it goes straight to checkout."""
    if not STRIPE or slug not in PLAN_TITLES:
        return None
    return PLAN_TITLES[slug], [(OFFERS[o][3], "Yearly" if o.endswith("yearly") else "Monthly", link(o)) for o in CHECKOUTS[slug][1]]


def lfa(ls_url, offer, code):
    """Listener-offer checkout: yearly plan with the code filled in."""
    if STRIPE:
        return f"{link(offer)}?prefilled_promo_code={code}"
    return ls_url + ("&" if "?" in ls_url else "?") + f"checkout[discount_code]={code}"


# Wording that names the checkout.
SOLD_BY = "Secure checkout by Stripe." if STRIPE else "Secure checkout by Lemon Squeezy."
KEY_STEP = "It comes in its own email from CleartrackApps." if STRIPE else "It's in your receipt."
KEY_FAQ = ("Your license key arrives in an email from CleartrackApps, separate from your receipt." if STRIPE
           else "Your license key arrives in your receipt email.")
PRIVACY = ("Purchases go through Link, Stripe's checkout service, so I never see your card number. Your card statement will show LINK.COM."
           if STRIPE else "Purchases go through Lemon Squeezy, my secure checkout, so I never see your card number.")


def sql(mode):
    bad = problems(CFG, mode)
    if bad:
        sys.exit("STOP: not complete.\n  " + "\n  ".join(bad))
    rows = []
    for name, (app, variant, plan, price) in OFFERS.items():
        p = CFG["stripe"][mode][name]["product"]
        rows.append(f"  ('{p}', {'true' if mode == 'live' else 'false'}, '{app}', {variant}, {repr(plan) if plan else 'null'})")
    return ("insert into public.ct_stripe_products (stripe_product, livemode, product, variant_id, variant_name) values\n"
            + ",\n".join(rows)
            + "\non conflict (stripe_product) do update set livemode = excluded.livemode, product = excluded.product,\n"
              "  variant_id = excluded.variant_id, variant_name = excluded.variant_name;")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--sql"] and a[1:] in (["live"], ["sandbox"]):
        print(sql(a[1]))
    elif a == ["--apply"]:
        for cmd in (["build.py", "--go"], ["build_budget.py"], ["build_csp.py"], ["build_savings.py"], ["build_lfa.py"]):
            subprocess.run([sys.executable, str(ROOT / cmd[0]), *cmd[1:]], check=True, cwd=ROOT)
        print("Checkout pages rebuilt for", CFG["provider"])
    elif a:
        sys.exit(__doc__)
    else:
        print("Checkout is on:", CFG["provider"])
        for mode in ("sandbox", "live"):
            bad = problems(CFG, mode)
            print(f"{mode}: {'complete' if not bad else str(len(bad)) + ' ids still needed'}")
