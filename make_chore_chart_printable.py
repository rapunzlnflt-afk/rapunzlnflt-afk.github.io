#!/usr/bin/env python3
"""Makes the free chore chart printables in ./chore-chart-for-multiple-kids/:
US-letter weekly chore charts for 2, 3 and 4 kids (a block per child with
chore, pays, Sun-Sat check boxes and an earned-this-week line), a filled-in
example for a sample family, and preview PNGs for the page. The QR code opens
/go/chore-chart-printable/ so scans count as their own row in Cloudflare.
"""
import io, pathlib, subprocess
import qrcode
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

OUT = pathlib.Path(__file__).parent / "chore-chart-for-multiple-kids"
QR_URL = "https://cleartrackapps.com/go/chore-chart-printable/"
FD = "/usr/share/fonts/truetype/lato/"
for n, f in [("LB", "Lato-Black.ttf"), ("LBo", "Lato-Bold.ttf"), ("LR", "Lato-Regular.ttf"), ("LI", "Lato-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(n, FD + f))

# Puzzle Pig Garden Patch colors; kid colors match the app's avatar order.
SAGE = (0.31, 0.41, 0.22); INK = (0.20, 0.25, 0.16); MUTED = (0.40, 0.43, 0.37); LINE = (0.70, 0.72, 0.66)
KID = [(0.85, 0.50, 0.54), (0.47, 0.62, 0.35), (0.85, 0.68, 0.28), (0.45, 0.58, 0.74)]
PEN = (0.16, 0.24, 0.45)  # "handwriting" ink on the example sheet
DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
W, H = letter
M = 36

EXAMPLE = [
    ("Sophie", [("Make bed", "$0.50", "1111101"), ("Feed Buster", "$0.75", "1111111"), ("Homework", "$1", "11110"),
                ("Clean room", "$2", "0000010")]),
    ("Leo", [("Make bed", "$0.50", "1101100"), ("Homework", "$1", "11111"), ("Clean room", "$2", "0000001"),
             ("Set the table", "$0.50", "1111011")]),
    ("Maya", [("Make bed", "$0.50", "1111111"), ("Feed Buster", "$0.75", "0101010"),
              ("Water the plants", "$0.50", "0000100"), ("Practice piano", "$1", "1010100")]),
]


def qr_img():
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(QR_URL); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="black", back_color="white").save(b, format="PNG"); b.seek(0)
    return ImageReader(b)


def check(c, x, y, s):
    c.setStrokeColorRGB(*PEN); c.setLineWidth(1.8); c.setLineCap(1)
    p = c.beginPath(); p.moveTo(x + s * .2, y + s * .5); p.lineTo(x + s * .42, y + s * .25); p.lineTo(x + s * .82, y + s * .78)
    c.drawPath(p, stroke=1, fill=0); c.setLineCap(0)


def sheet(path, kids, example=None):
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle(f"Weekly Chore Chart for {kids} Kids"); c.setAuthor("CleartrackApps")
    # header
    c.drawImage(str(OUT / "puzzle-pig-icon.png"), M, H - M - 30, 30, 30, mask="auto")
    c.setFillColorRGB(*SAGE); c.setFont("LB", 13); c.drawString(M + 38, H - M - 13, "Puzzle Pig")
    c.setFillColorRGB(*MUTED); c.setFont("LR", 9.5); c.drawString(M + 38, H - M - 26, "Free printable chore chart")
    c.setFillColorRGB(*INK); c.setFont("LB", 26); c.drawString(M, H - M - 64, "Weekly Chore Chart")
    c.setFillColorRGB(*SAGE); c.setFont("LBo", 13); c.drawString(M, H - M - 83, f"For {kids} kids  \u00b7  one row per chore, one box per day")
    c.setFillColorRGB(*INK); c.setFont("LBo", 10.5)
    y = H - M - 108
    c.drawString(M, y, "Week of"); c.setStrokeColorRGB(*LINE); c.setLineWidth(.8); c.line(M + 46, y - 2, M + 190, y - 2)
    if example:
        c.setFillColorRGB(*PEN); c.setFont("LI", 12); c.drawString(M + 52, y + 1, "Jan 4")
    c.setFillColorRGB(*MUTED); c.setFont("LR", 9.5)
    c.drawRightString(W - M, y, "Check a box each day the chore is done. Add up what each child earned on Saturday.")

    # kid blocks
    top = y - 16
    foot_top = M + 84
    gap = 12
    bh = (top - foot_top - gap * (kids - 1)) / kids
    name_w = 170; pay_w = 46; day_w = (W - 2 * M - name_w - pay_w) / 7
    for k in range(kids):
        col = KID[k % len(KID)]
        by = top - k * (bh + gap) - bh
        c.setStrokeColorRGB(*col); c.setLineWidth(1.4); c.roundRect(M, by, W - 2 * M, bh, 8, stroke=1, fill=0)
        # name band
        band = 24
        c.setFillColorRGB(*[1 - (1 - v) * .18 for v in col]); c.setStrokeColorRGB(*col)
        c.saveState(); cp = c.beginPath(); cp.roundRect(M, by, W - 2 * M, bh, 8); c.clipPath(cp, stroke=0, fill=0)
        c.rect(M, by + bh - band, W - 2 * M, band, stroke=0, fill=1); c.restoreState()
        c.setFillColorRGB(*col); c.circle(M + 16, by + bh - band / 2, 8, stroke=0, fill=1)
        c.setFillColorRGB(*INK); c.setFont("LBo", 10.5); c.drawString(M + 30, by + bh - band / 2 - 3.6, "Name")
        c.setStrokeColorRGB(*LINE); c.setLineWidth(.8); c.line(M + 62, by + bh - band / 2 - 5, M + 230, by + bh - band / 2 - 5)
        c.drawString(W - M - 170, by + bh - band / 2 - 3.6, "Earned this week  $")
        c.line(W - M - 62, by + bh - band / 2 - 5, W - M - 12, by + bh - band / 2 - 5)
        if example and k < len(example):
            nm, rows_ex = example[k]
            earned = f"{sum(float(pay.strip('$')) * done.count('1') for _, pay, done in rows_ex):.2f}"
            c.setFillColorRGB(*PEN); c.setFont("LI", 13); c.drawString(M + 68, by + bh - band / 2 - 3, nm)
            c.drawString(W - M - 58, by + bh - band / 2 - 3, earned.strip("$"))
            c.setFillColorRGB(1, 1, 1); c.setFont("LB", 8.5); c.drawCentredString(M + 16, by + bh - band / 2 - 3, nm[0])
        # column heads
        hy = by + bh - band - 14
        c.setFillColorRGB(*MUTED); c.setFont("LBo", 8.5)
        c.drawString(M + 10, hy, "Chore"); c.drawCentredString(M + name_w + pay_w / 2, hy, "Pays")
        for d in range(7):
            c.drawCentredString(M + name_w + pay_w + day_w * d + day_w / 2, hy, DAYS[d])
        # rows
        area_top = hy - 6; area_bot = by + 8
        rows = max(3, min(7, int((area_top - area_bot) // 21.5)))
        rh = (area_top - area_bot) / rows
        box = min(rh - 7, day_w - 12, 17)
        for r in range(rows):
            ry = area_top - (r + 1) * rh
            c.setStrokeColorRGB(*LINE); c.setLineWidth(.7)
            c.line(M + 10, ry + 4, M + name_w - 8, ry + 4)
            c.line(M + name_w + 6, ry + 4, M + name_w + pay_w - 6, ry + 4)
            for d in range(7):
                bx = M + name_w + pay_w + day_w * d + (day_w - box) / 2
                c.setStrokeColorRGB(*LINE); c.setLineWidth(1); c.roundRect(bx, ry + (rh - box) / 2, box, box, 3.5, stroke=1, fill=0)
            if example and k < len(example) and r < len(example[k][1]):
                ch, pay, done = example[k][1][r]
                c.setFillColorRGB(*PEN); c.setFont("LI", 12); c.drawString(M + 12, ry + 7, ch)
                c.drawCentredString(M + name_w + pay_w / 2, ry + 7, pay)
                for d, v in enumerate(done):
                    if v == "1":
                        bx = M + name_w + pay_w + day_w * d + (day_w - box) / 2
                        check(c, bx, ry + (rh - box) / 2, box)
    # footer
    fy = M
    c.setStrokeColorRGB(0.85, 0.87, 0.83); c.setLineWidth(.8); c.line(M, fy + 76, W - M, fy + 76)
    c.drawImage(qr_img(), W - M - 64, fy, 64, 64)
    c.setFillColorRGB(*INK); c.setFont("LB", 12.5); c.drawString(M, fy + 52, "Rather do this on your phones?")
    c.setFont("LR", 10.5)
    c.drawString(M, fy + 35, "With the Puzzle Pig app, each child taps \u201cI Did It!\u201d and you approve it on your phone.")
    c.drawString(M, fy + 21, "Earnings land in Save, Spend and Give jars. Pay once, no subscription. Free demo first.")
    c.setFillColorRGB(*SAGE); c.setFont("LBo", 10.5); c.drawString(M, fy + 4, "cleartrackapps.com/puzzle-pig-how-it-works")
    c.showPage(); c.save()


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    jobs = [("chore-chart-2-kids", 2, None), ("chore-chart-3-kids", 3, None), ("chore-chart-4-kids", 4, None),
            ("chore-chart-example", 3, EXAMPLE)]
    for slug, n, ex in jobs:
        pdf = OUT / f"{slug}.pdf"; sheet(pdf, n, ex)
        subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", str(pdf), str(OUT / f"{slug}-preview")], check=True)
        print("wrote", pdf)
