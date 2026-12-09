#!/usr/bin/env python3
"""Makes the free savings goal tracker printables in ./savings-goal-tracker-printable/:
three US-letter PDFs (a $1,000 emergency fund in 100 boxes of $10, a $500 goal in
50 boxes of $10, and a blank 100-box grid) plus preview PNGs for the page. Boxes
are colored in order, like Bootstraps' even-box grids. The QR code opens
/go/savings-printable/ so scans count as their own row in Cloudflare.
"""
import io, pathlib, subprocess
import qrcode
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

OUT = pathlib.Path(__file__).parent / "savings-goal-tracker-printable"
QR_URL = "https://cleartrackapps.com/go/savings-printable/"
FD = "/usr/share/fonts/truetype/lato/"
for n, f in [("LB", "Lato-Black.ttf"), ("LBo", "Lato-Bold.ttf"), ("LR", "Lato-Regular.ttf")]:
    pdfmetrics.registerFont(TTFont(n, FD + f))
SAGE = (0.27, 0.39, 0.33); INK = (0.15, 0.18, 0.16); MUTED = (0.42, 0.46, 0.44); LINE = (0.62, 0.68, 0.65)
W, H = letter

def qr_img():
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(QR_URL); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="black", back_color="white").save(b, format="PNG"); b.seek(0)
    return ImageReader(b)

def sheet(path, title, sub, rows, box_label, blank=False):
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle(title + " Savings Tracker"); c.setAuthor("CleartrackApps")
    m = 42
    c.drawImage(str(OUT / "bootstraps-icon.png"), m, H - m - 30, 30, 30, mask="auto")
    c.setFillColorRGB(*SAGE); c.setFont("LB", 13); c.drawString(m + 38, H - m - 13, "Bootstraps")
    c.setFillColorRGB(*MUTED); c.setFont("LR", 9.5); c.drawString(m + 38, H - m - 26, "Free printable savings tracker")
    c.setFillColorRGB(*INK); c.setFont("LB", 30); c.drawString(m, H - m - 72, title)
    c.setFillColorRGB(*SAGE); c.setFont("LBo", 14); c.drawString(m, H - m - 94, sub)
    c.setFillColorRGB(*INK); c.setFont("LR", 11)
    c.drawString(m, H - m - 116, "Color in one box each time you set money aside. Fill them in order and watch the page fill up.")
    # fields
    y = H - m - 148; c.setFont("LBo", 10.5); c.setStrokeColorRGB(*LINE); c.setLineWidth(0.8)
    fields = [("I'm saving for", 150), ("Start date", 80), ("Target date", 0)]
    if blank:
        fields = [("I'm saving for", 170), ("Goal $", 70), ("Each box $", 0)]
    x = m
    for lab, wl in fields:
        c.setFillColorRGB(*INK); c.drawString(x, y, lab); lw = c.stringWidth(lab, "LBo", 10.5)
        if wl == 0: wl = W - m - (x + lw + 5)
        c.line(x + lw + 5, y - 2, x + lw + 5 + wl, y - 2); x += lw + wl + 18
    if blank:
        y2 = y - 26; x = m
        for lab, wl in [("Start date", 110), ("Target date", 110)]:
            c.drawString(x, y2, lab); lw = c.stringWidth(lab, "LBo", 10.5)
            c.line(x + lw + 5, y2 - 2, x + lw + 5 + wl, y2 - 2); x += lw + wl + 18
        y = y2
    # grid
    cols = 10; gap = 5; tot_w = 46
    gw = W - 2 * m - tot_w; box = (gw - gap * (cols - 1)) / cols; bh = min(box, 37 if blank else 39.5) if rows > 5 else 66
    top = y - (20 if blank else 26)
    c.setFont("LBo", 8.5); c.setFillColorRGB(*MUTED); c.drawRightString(W - m, top + 6, "Saved")
    for r in range(rows):
        by = top - (r + 1) * bh - r * gap
        for k in range(cols):
            bx = m + k * (box + gap)
            c.setStrokeColorRGB(*LINE); c.setLineWidth(1); c.setDash(3, 2.5)
            c.roundRect(bx, by, box, bh, 6, stroke=1, fill=0); c.setDash()
            c.setFillColorRGB(0.55, 0.6, 0.57); c.setFont("LBo", 9)
            n = r * cols + k + 1
            c.drawString(bx + 4, by + bh - 11, str(n))
            if box_label:
                c.setFont("LBo", 11); c.setFillColorRGB(*MUTED); c.drawCentredString(bx + box / 2, by + bh / 2 - 6, box_label)
        c.setFillColorRGB(*SAGE); c.setFont("LBo", 10.5)
        if box_label:
            amt = int(box_label.strip("$")) * cols * (r + 1)
            c.drawRightString(W - m, by + bh / 2 - 4, f"${amt:,}")
        else:
            c.setStrokeColorRGB(*LINE); c.line(W - m - 38, by + bh / 2 - 6, W - m, by + bh / 2 - 6)
    grid_bottom = top - rows * bh - (rows - 1) * gap
    # footer
    fy = m
    c.setStrokeColorRGB(0.85, 0.88, 0.86); c.setLineWidth(0.8); c.line(m, fy + 78, W - m, fy + 78)
    c.drawImage(qr_img(), W - m - 66, fy, 66, 66)
    c.setFillColorRGB(*INK); c.setFont("LB", 12.5); c.drawString(m, fy + 52, "Want it on your phone?")
    c.setFont("LR", 10.5); c.setFillColorRGB(*INK)
    c.drawString(m, fy + 35, "The Bootstraps app fills in the boxes for you, shows what to set aside each payday,")
    c.drawString(m, fy + 21, "and works offline with no bank login. Pay once, no subscription. Free demo first.")
    c.setFillColorRGB(*SAGE); c.setFont("LBo", 10.5); c.drawString(m, fy + 4, "cleartrackapps.com/savings")
    assert grid_bottom > fy + 92, (path, grid_bottom)
    c.showPage(); c.save()

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    jobs = [("emergency-fund-savings-tracker", "Emergency Fund", "$1,000 goal  \u00b7  100 boxes of $10", 10, "$10", False),
            ("500-savings-goal-tracker", "$500 Savings Goal", "$500 goal  \u00b7  50 boxes of $10", 5, "$10", False),
            ("blank-savings-goal-tracker", "My Savings Goal", "100 boxes  \u00b7  you choose the amount", 10, "", True)]
    for slug, t, s, rows, lab, blank in jobs:
        pdf = OUT / f"{slug}.pdf"; sheet(pdf, t, s, rows, lab, blank)
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", str(pdf), str(OUT / f"{slug}-preview")], check=True)
        print("wrote", pdf)
