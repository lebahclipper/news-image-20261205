#!/usr/bin/env python3
"""Repaint the inaccurate bands of the v1 front page for 5 December 2026.

The AI-generated base is strong (masthead with the right date, numbers
strip frame, three lead illustrations that match the day's stories, a
7+3 story grid, world map, ALSO ON list and DATE CHECK box) but it
invented facts: the sub-headline, the numbers, the three lead headlines
and summaries (RBI "holds rate" is wrong — it hiked), the ten-card grid
(duplicated "8" badges, duplicated archive story, invented stories),
the briefs and the date check are all wrong or made up. This script
paints over those bands and redraws them with verified 5 December
stories, exact text and numbering, in the same newspaper style.

Base image is 1600x1600; output is resized to 1024x1024 JPEG.
"""
import os
from PIL import Image, ImageDraw, ImageFont

SRC = "/home/hatch/workspace/goals/news-image-5-december-bounty/assets/media-generation-news-front-page-5dec2026-0-3375438e-96dc-46d2-b2db-39104485eb16.webp"
OUT = "/home/hatch/workspace/goals/news-image-5-december-bounty/entry.png"

# ---------- fonts ----------
def font(name, size):
    for base in ("/usr/share/fonts/truetype/liberation/",
                 "/usr/share/fonts/truetype/dejavu/"):
        try:
            return ImageFont.truetype(base + name, size)
        except OSError:
            continue
    return ImageFont.load_default()

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)

# ---------- palette ----------
PAPER = (250, 243, 227)
INK = (26, 26, 26)
NAVY = (23, 35, 61)
KICKER_RED = (163, 30, 34)
SUMMARY = (58, 58, 58)
SOURCE = (90, 90, 90)
RULE = (150, 140, 125)
BADGE_RED = (178, 34, 34)
PILL = {"CONFIRMED": (46, 125, 50), "OFFICIAL": (31, 95, 168),
        "REPORTED": (176, 138, 10), "CLAIM": (217, 115, 22),
        "TODAY": (176, 138, 10)}

# ---------- data ----------
SUBHEAD = [
    "•  SAROV BLAST KILLS 5   •   US SHEDS 6,000 JOBS   •   RBI HIKES RATE TO 6%",
    "•  BOLTON JAILED 6 MONTHS   •   BITCOIN SLIDES BELOW $50K",
]

NUMBERS = [
    ("5", "KILLED IN SAROV\nBLAST"),
    ("-6,000", "US JOBS LOST\nIN NOVEMBER"),
    ("4.0%", "US JOBLESS\nRATE"),
    ("6.0%", "RBI REPO RATE\nAFTER 50BP HIKE"),
    ("500", "GAZA TROOPS\nIN 30–60 DAYS"),
    ("32", "DEAD IN ODISHA\nHOOCH TRAGEDY"),
]
NUM_BOXES = [(117, 333), (348, 552), (567, 791),
             (806, 1006), (1021, 1234), (1249, 1477)]

LEADS = [
    # (x0, x1, headline, summary, source, pill)
    (115, 545, "BLAST AT SAROV NUCLEAR CENTRE KILLS FIVE",
     "Explosion and fire at Russia's main nuclear arms research centre; "
     "ministry says no fissile material was present and radiation is normal.",
     "REUTERS", "CONFIRMED"),
    (575, 1015, "US SHEDS 6,000 JOBS AS JOBLESS RATE FALLS TO 4.0%",
     "November payrolls fall against a +90,000 forecast; October revised "
     "down to +144,000. The soft report complicates the Fed's next call.",
     "BLS · REUTERS", "CONFIRMED"),
    (1045, 1485, "RBI DELIVERS JUMBO 50BP HIKE TO 6.0%",
     "India's central bank surprises with its biggest rise since 2022 as "
     "inflation tops 6%; governor Malhotra keeps a 'calibrated tightening' stance.",
     "RBI · WSJ", "CONFIRMED"),
]

# (num, kicker, headline, summary, source, status, icon)
STORIES = [
    (4, "LEBANON · UNREST", "Grenade attack wounds soldiers in Lebanon",
     "Blast hits troops amid Hezbollah protests; three soldiers hurt.",
     "AL JAZEERA", "REPORTED", "blast"),
    (5, "GAZA · DIPLOMACY", "Gaza force could enter in 30–60 days",
     "Board of Peace head tells AP a 500-troop force may deploy soon.",
     "AP", "CONFIRMED", "flag"),
    (6, "US · JUSTICE", "Bolton jailed for six months",
     "Ex-Trump adviser sentenced in Maryland for mishandling classified info.",
     "AP", "CONFIRMED", "court"),
    (7, "CRYPTO · MARKETS", "Bitcoin slides below $50,000",
     "Crypto falls on mounting encryption-security fears; fear gauge at record low.",
     "WSJ", "CONFIRMED", "percent"),
    (8, "WORLD CHESS", "Gukesh–Sindarov Game 9 drawn",
     "41-move draw in Geneva; Sindarov keeps a two-point lead at 5.5–3.5.",
     "THE HINDU", "CONFIRMED", "chess"),
    (9, "PAKISTAN · SECURITY", "Militants seize hostages at mine site",
     "Gunmen take hostages at a Barrick mining project, reports say.",
     "AP", "REPORTED", "blast"),
    (10, "US · POLITICS", "Trump heads to Arizona chip plant",
     "President touts AI jobs at TSMC factory after a week of Nvidia headlines.",
     "AP", "CONFIRMED", "plane"),
    (11, "ISRAEL · POLITICS", "Eisenkot races to form government",
     "Opposition leader has until Sunday to notify the president in a bid to oust Netanyahu.",
     "GUARDIAN", "REPORTED", "clock"),
    (12, "US · JUSTICE", "Court lets Hasan execution proceed",
     "Supreme Court declines to halt the Fort Hood attacker's firing-squad execution.",
     "AP", "CONFIRMED", "court"),
    (13, "EUROPE · SECURITY", "Russia summons UK, French envoys",
     "Moscow protests over a 'transcript' plot claim both capitals ridicule as fake.",
     "GUARDIAN", "REPORTED", "flag"),
]

BRIEFS = [
    ("PHILIPPINES", "Duterte testifies at impeachment trial; wealth charge tops 817m pesos", "AP"),
    ("HORN OF AFRICA", "UN seeks $2.8bn to avert famine and malnutrition", "UN"),
    ("CONGO", "Rebel violence rages a year after Trump peace claim", "AP"),
    ("SHIPPING", "IMO delays global emissions-fee decision again", "AP"),
    ("HAITI", "Haiti, Salvadoran forces secure base against gangs", "AP"),
    ("TEXAS", "4 deputies shot, suspect dead after standoff", "AP"),
    ("KENNEDY CENTER", "Judge allows 2-year closure for renovation", "AP"),
    ("BUFFETT", "Warren Buffett buried in small ceremony at 96", "AP"),
    ("WEF", "Lagarde offered top WEF job after leaving ECB", "AP"),
    ("LA SCALA", "'Otello' dedicated to Kyiv Opera House", "AP"),
    ("INDIA", "Cheetah births 4 cubs at Kuno; population now 66", "TOI"),
    ("INDIA", "Gagan Narang unopposed as Olympic body chief", "TOI"),
    ("FOOTBALL", "2026 World Cup draw held in Washington", "FIFA"),
    ("US", "Trump loses bid to sell seized oil tanker", "WSJ"),
    ("HORMUZ", "Tanker blast near Hormuz; US hits Iranian sea drone", "THE HINDU"),
    ("GERMANY", "EU budget plan to lock in Ukraine aid", "MILDGRIM"),
]

DATE_CHECK = ("Kyiv mall strike tolls (2–3 Dec) · Iran tanker-mine claim (3 Dec) · "
              "Epstein files bill (3 Dec) · Huang Senate hearing (3 Dec) · "
              "Europa Clipper flyby (3 Dec) · Nepal missing declared dead (3 Dec) · "
              "India parliament vote (3 Dec) · Kim's return from China (4 Dec)")

# ---------- helpers ----------
def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def pill(d, x, y, label):
    f = SANS_B(11)
    w = d.textlength(" " + label + " ", font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 16], radius=8, fill=PILL[label])
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w

def draw_icon(d, kind, x, y, w, h):
    """Simple flat motif inside the card's coloured header band."""
    bg = {"clock": (31, 42, 61), "train": (46, 125, 79), "percent": (23, 35, 61),
          "cross": (178, 60, 48), "sun": (217, 115, 22), "court": (90, 90, 96),
          "flag": (220, 233, 242), "blast": (43, 43, 48), "plane": (90, 140, 190),
          "chess": (31, 42, 61)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=bg)
    cx, cy = x + w // 2, y + h // 2
    if kind == "clock":
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(255, 255, 255), width=2)
        d.line([cx, cy, cx, cy - 8], fill=(255, 255, 255), width=2)
        d.line([cx, cy, cx + 6, cy + 4], fill=(255, 255, 255), width=2)
    elif kind == "percent":
        f = SANS_B(24)
        t = "%"
        d.text((cx - d.textlength(t, font=f) / 2, cy - 14), t, font=f,
               fill=(255, 255, 255))
    elif kind == "court":
        d.polygon([(cx - 22, cy + 1), (cx, cy - 11), (cx + 22, cy + 1)],
                  fill=(255, 255, 255))
        for i in range(4):
            d.rectangle([cx - 19 + i * 11, cy + 4, cx - 13 + i * 11, cy + 13],
                        fill=(255, 255, 255))
        d.rectangle([cx - 24, cy + 13, cx + 24, cy + 15], fill=(255, 255, 255))
    elif kind == "flag":
        d.rectangle([cx - 2, cy - 14, cx + 2, cy + 15], fill=(90, 90, 90))
        for i, c in enumerate(((0, 114, 206), (0, 0, 0), (255, 255, 255))):
            d.rectangle([cx + 2, cy - 14 + i * 5, cx + 28, cy - 9 + i * 5], fill=c)
    elif kind == "blast":
        import math
        pts = []
        for i in range(16):
            r = 15 if i % 2 == 0 else 6
            ang = i * math.pi / 8
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(255, 180, 60))
    elif kind == "plane":
        d.polygon([(cx - 20, cy), (cx + 22, cy - 5), (cx + 13, cy + 1),
                   (cx + 22, cy + 7), (cx - 20, cy + 4)], fill=(255, 255, 255))
        d.polygon([(cx - 4, cy - 3), (cx + 5, cy - 13), (cx + 9, cy - 3)],
                  fill=(255, 255, 255))
    elif kind == "chess":
        s = 7
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([cx - 14 + c * s, cy - 14 + r * s,
                                 cx - 14 + (c + 1) * s, cy - 14 + (r + 1) * s],
                                fill=(255, 255, 255))

# ---------- build ----------
im = Image.open(SRC).convert("RGB")
W, H = im.size
d = ImageDraw.Draw(im)

# ===== 0. sub-headline: y 252-308 =====
d.rectangle([110, 250, 1550, 310], fill=PAPER)
fh = SANS_B(19)
ty = 258
for ln in SUBHEAD:
    d.text(((W - d.textlength(ln, font=fh)) / 2, ty), ln, font=fh, fill=INK)
    ty += 24

# ===== 1. numbers strip boxes: y 383-514 =====
for (bx0, bx1), (num, cap) in zip(NUM_BOXES, NUMBERS):
    d.rectangle([bx0, 383, bx1, 514], fill=PAPER)
    d.rectangle([bx0, 383, bx1, 514], outline=NAVY, width=2)
    cx = (bx0 + bx1) / 2
    fn = SERIF_B(56)
    d.text((cx - d.textlength(num, font=fn) / 2, 392), num, font=fn, fill=BADGE_RED)
    fc = SANS_B(14)
    ty = 456
    for ln in cap.split("\n"):
        d.text((cx - d.textlength(ln, font=fc) / 2, ty), ln, font=fc, fill=INK)
        ty += 18

# ===== 2. lead headlines + summaries: y 680-875, three columns =====
for x0, x1, headline, summary, source, status in LEADS:
    d.rectangle([x0, 680, x1, 935], fill=PAPER)
    cx = (x0 + x1) / 2
    tw = x1 - x0
    fsize = 30
    while fsize > 22:
        fh = SERIF_B(fsize)
        lines = wrap(d, headline, fh, tw)
        if len(lines) <= 3:
            break
        fsize -= 1
    ty = 686
    for ln in lines[:3]:
        d.text((cx - d.textlength(ln, font=fh) / 2, ty), ln, font=fh, fill=INK)
        ty += fsize + 4
    fs = SANS(15)
    sl = wrap(d, summary, fs, tw - 10)[:3]
    ty += 6
    for ln in sl:
        d.text((cx - d.textlength(ln, font=fs) / 2, ty), ln, font=fs, fill=SUMMARY)
        ty += 19
    sy = ty + 4
    d.text((cx - d.textlength(source, font=SERIF_I(13)) / 2, sy), source,
           font=SERIF_I(13), fill=KICKER_RED)
    pill(d, x1 - 92, sy - 2, status)

# ===== 3. story grid: row 1 = 7 cards y 948-1105, row 2 = 3 cards y 1120-1295 =====
def draw_card(x, y, w, h, num, kicker, headline, summary, source, status, icon):
    d.rectangle([x, y, x + w, y + h], fill=PAPER)
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    draw_icon(d, icon, x + 1, y + 1, w - 2, 38)
    bx, by = x + 20, y + 20
    d.ellipse([bx - 13, by - 13, bx + 13, by + 13], fill=BADGE_RED)
    fnum = SANS_B(20)
    d.text((bx - d.textlength(str(num), font=fnum) / 2, by - 11), str(num),
           font=fnum, fill=(255, 255, 255))
    tx = x + 5
    tw = w - 10
    ty = y + 44
    d.text((tx, ty), kicker, font=SANS_B(12), fill=KICKER_RED)
    ty += 16
    fsize = 17
    while fsize > 14:
        fh = SERIF_B(fsize)
        lines = wrap(d, headline, fh, tw)
        if len(lines) <= 2:
            break
        fsize -= 1
    for ln in lines[:2]:
        d.text((tx, ty), ln, font=fh, fill=INK)
        ty += fsize + 2
    fsize = 12
    while fsize > 10:
        fs = SANS(fsize)
        sl = wrap(d, summary, fs, tw)
        if len(sl) <= 2:
            break
        fsize -= 1
    for ln in sl[:2]:
        d.text((tx, ty), ln, font=fs, fill=SUMMARY)
        ty += fsize + 3
    sy = y + h - 17
    d.text((tx, sy), source, font=SERIF_I(11), fill=SOURCE)
    pill(d, x + w - 88, sy - 1, status)

for idx, st in enumerate(STORIES):
    num, kicker, headline, summary, source, status, icon = st
    if idx < 7:
        x = 105 + idx * 208
        draw_card(x, 948, 200, 157, num, kicker, headline, summary, source, status, icon)
    else:
        x = 105 + (idx - 7) * 208
        draw_card(x, 1120, 200, 175, num, kicker, headline, summary, source, status, icon)
d.line([105, 1106, 1550, 1106], fill=RULE, width=2)

# ===== 4. ALSO ON briefs: x 730-1490, y 1150-1490, two columns x 8 rows =====
d.rectangle([730, 1150, 1490, 1490], fill=PAPER)
rowh = 42
for i, (kick, text, src) in enumerate(BRIEFS):
    col = i // 8
    row = i % 8
    bx = 735 + col * 380
    by = 1152 + row * rowh
    d.rectangle([bx, by + 5, bx + 8, by + 13], fill=KICKER_RED)
    f = SANS(13)
    fb = SANS_B(13)
    lead = kick + " "
    full = lead + text
    lines = wrap(d, full, f, 360)
    # draw first line with bold kicker
    d.text((bx + 14, by), lead, font=fb, fill=INK)
    rest = full[len(lead):]
    first = lines[0][len(lead):] if lines and lines[0].startswith(lead) else (lines[0] if lines else "")
    d.text((bx + 14 + d.textlength(lead, font=fb), by), first, font=f, fill=INK)
    if len(lines) > 1:
        d.text((bx + 14, by + 17), lines[1], font=f, fill=INK)
        sy = by + 17
    else:
        sy = by
    fs = SANS(11)
    sw = d.textlength(src, font=fs)
    d.text((bx + 372 - sw, sy + 1), src, font=fs, fill=SOURCE)

# ===== 5. DATE CHECK box: x 730-1490, y 1495-1570 =====
d.rectangle([730, 1495, 1490, 1570], fill=PAPER)
d.rectangle([730, 1495, 1490, 1570], outline=KICKER_RED, width=2)
d.text((740, 1501), "DATE CHECK — NOT 5 DECEMBER, LEFT OUT:",
       font=SANS_B(13), fill=KICKER_RED)
flines = wrap(d, DATE_CHECK, SANS(12), 735)
ty = 1522
for ln in flines[:2]:
    d.text((740, ty), ln, font=SANS(12), fill=INK)
    ty += 15

# ===== 6. bottom caption line =====
cap = ("Every story above happened or was first reported on Saturday 5 December 2026 "
       "(any time zone). Scenes are editorial illustrations, not photographs.   "
       "CONFIRMED 2+ outlets · OFFICIAL court/agency · CLAIM unverified · REPORTED single outlet")
fc = SANS(12)
d.text(((W - d.textlength(cap, font=fc)) / 2, 1581), cap, font=fc, fill=SOURCE)

# grain so the repainted flat areas blend with the textured page
grain = Image.effect_noise((W, H), 12).convert("RGB")
im = Image.blend(im, grain, 0.04)
out = im.resize((1024, 1024), Image.LANCZOS)
out.save(OUT, format="JPEG", quality=90, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
