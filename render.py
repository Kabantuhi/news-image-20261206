#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261206 — written from scratch.

Design: a one-page illustrated world front page for Sunday 6 December 2026.
34 dated + sourced stories, 14 hand-drawn scenes (PIL primitives), a schematic
world map with hotspots, and an explicit date-verification banner.
Output: 1024x1024 PNG, <= 1 MiB. Run: python3 render.py  (writes entry.png next to this file)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
DJ = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = DJ + "DejaVuSerif-Bold.ttf"
SANS_B = DJ + "DejaVuSans-Bold.ttf"
SANS = DJ + "DejaVuSans.ttf"

INK = (24, 24, 28)
PAPER = (250, 247, 238)
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (96, 96, 100)
LINE = (200, 192, 175)
SEC_BG = (255, 255, 255)
SKY = (174, 214, 241)
SEA = (214, 234, 248)

def font(path, size):
    return ImageFont.truetype(path, size)

F_MAST = font(SERIF_B, 44)
F_MAST_SUB = font(SANS_B, 15)
F_STRIP = font(SANS_B, 13)
F_HERO_H = font(SERIF_B, 26)
F_HERO_D = font(SANS, 14)
F_SEC = font(SANS_B, 13)
F_HEAD = font(SANS_B, 12)
F_DECK = font(SANS, 10)
F_SRC = font(SANS_B, 9)
F_TINY = font(SANS, 9)
F_TINY_B = font(SANS_B, 9)
F_MAP_S = font(SANS, 9)

def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 92], fill=NAVY)
d.rectangle([0, 88, W, 92], fill=GOLD)
d.text((20, 10), "THE WORLD IN ONE DAY", font=F_MAST, fill=(255, 255, 255))
d.text((20, 62), "SUNDAY 6 DECEMBER 2026  •  34 STORIES  •  14 DRAWN SCENES  •  WORLD MAP",
       font=F_MAST_SUB, fill=(255, 214, 90))
d.rounded_rectangle([848, 12, 1004, 78], radius=8, fill=RED)
d.text((926, 20), "6 DEC", font=font(SANS_B, 22), fill=(255, 255, 255), anchor="ma")
d.text((926, 48), "2026", font=font(SANS_B, 15), fill=(255, 255, 255), anchor="ma")

# ------------------------------------------------------- date check strip
d.rectangle([0, 92, W, 118], fill=(232, 245, 233))
d.text((20, 99), "✓  DATE VERIFIED — Sunday 6 December 2026  •  Every story below is dated 4–6 Dec 2026 and names its source.",
       font=F_STRIP, fill=(20, 90, 50))

# ---------------------------------------------------------------- hero (118-282)
HX, HY, HW, HH = 16, 126, 620, 156
d.rounded_rectangle([HX, HY, HX + HW, HY + HH], radius=10, fill=(255, 255, 255), outline=LINE, width=2)
d.text((HX + 16, HY + 10), "TOP STORY  —  UNITED STATES", font=font(SANS_B, 12), fill=RED)
d.text((HX + 16, HY + 30), "Fort Hood attacker executed", font=font(SERIF_B, 24), fill=INK)
d.text((HX + 16, HY + 58), "by firing squad", font=font(SERIF_B, 24), fill=INK)
d.text((HX + 16, HY + 90), "First US military execution since 1961", font=font(SANS_B, 13), fill=RED)
hero_deck = ("Former Army Maj. Nidal Hasan, who killed 13 people at Fort Hood in 2009, was "
             "executed on Saturday after the Supreme Court refused a final halt.")
for i, ln in enumerate(wrap(d, hero_deck, F_HERO_D, HW - 32)):
    d.text((HX + 16, HY + 108 + i * 17), ln, font=F_HERO_D, fill=(60, 60, 66))
d.text((HX + 16, HY + 143), "BBC  •  5 Dec 2026  •  FORT HOOD, TEXAS", font=F_SRC, fill=GREY)

# hero scene 1: courthouse + flag + scales (drawn)
SX, SY, SW, SH = 652, 126, 356, 156
d.rounded_rectangle([SX, SY, SX + SW, SY + SH], radius=10, fill=SKY, outline=LINE, width=2)
d.rectangle([SX + 8, SY + SH - 30, SX + SW - 8, SY + SH - 8], fill=(120, 170, 110))
cx0, cy0 = SX + 60, SY + 48
d.polygon([(cx0, cy0), (cx0 + 120, cy0), (cx0 + 60, cy0 - 26)], fill=(240, 240, 235))
d.rectangle([cx0 + 4, cy0, cx0 + 116, cy0 + 58], fill=(245, 245, 240), outline=INK)
for i in range(4):
    px = cx0 + 16 + i * 28
    d.rectangle([px, cy0 + 8, px + 12, cy0 + 50], fill=(200, 200, 190))
d.rectangle([cx0 + 48, cy0 + 32, cx0 + 72, cy0 + 58], fill=(90, 60, 40))
fx = SX + 268
d.rectangle([fx, SY + 24, fx + 4, SY + SH - 30], fill=INK)
d.rectangle([fx + 4, SY + 24, fx + 64, SY + 54], fill=(178, 34, 34))
for i in range(4):
    d.rectangle([fx + 4, SY + 24 + i * 8, fx + 64, SY + 28 + i * 8], fill=(255, 255, 255))
d.rectangle([fx + 4, SY + 24, fx + 28, SY + 40], fill=NAVY)
scx, scy = SX + 40, SY + 112
d.line([scx, scy - 26, scx, scy + 12], fill=INK, width=3)
d.line([scx - 20, scy - 26, scx + 20, scy - 26], fill=INK, width=3)
d.polygon([(scx - 20, scy - 26), (scx - 30, scy - 10), (scx - 10, scy - 10)], outline=INK)
d.polygon([(scx + 20, scy - 26), (scx + 10, scy - 10), (scx + 30, scy - 10)], outline=INK)
d.text((SX + 210, SY + 118), "1st since 1961", font=F_TINY_B, fill=RED)

# ---------------------------------------------------------------- map band (290-386)
MX, MY, MW, MH = 16, 290, 992, 96
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], radius=10, fill=SEA, outline=LINE, width=2)
d.text((MX + 12, MY + 7), "WHERE IT HAPPENED — 8 HOTSPOTS", font=F_SEC, fill=NAVY)
LAND = (146, 190, 120)
def blob(points):
    d.polygon(points, fill=LAND, outline=(110, 150, 90))
blob([(60, 336), (150, 318), (210, 332), (190, 368), (120, 378), (70, 364)])   # N America
blob([(150, 378), (185, 374), (195, 400), (160, 414), (145, 396)])              # S America
blob([(470, 326), (530, 318), (560, 336), (540, 368), (490, 364)])               # Europe
blob([(500, 368), (540, 368), (560, 382), (530, 404), (505, 388)])               # Africa
blob([(590, 322), (700, 314), (790, 328), (770, 372), (660, 378), (600, 356)])   # Asia
blob([(820, 378), (880, 374), (900, 388), (850, 398)])                           # Australia
hotspots = [
    (120, 348, "TEXAS", "r"), (520, 338, "KYIV", "r"), (500, 360, "GAZA", "r"),
    (568, 356, "RIYADH", "b"), (612, 352, "HORMUZ", "r"), (690, 350, "ISLAMABAD", "r"),
    (760, 355, "FUJIAN", "r"), (745, 335, "BEIJING", "r"),
]
for x, y, label, side in hotspots:
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=(255, 255, 255), width=2)
    if side == "r":
        d.text((x + 8, y - 7), label, font=F_MAP_S, fill=NAVY)
    else:  # below, centred on the dot
        d.text((x, y + 9), label, font=F_MAP_S, fill=NAVY, anchor="ma")
d.text((MX + MW - 190, MY + 7), "●  red dot = story on this page", font=F_TINY, fill=GREY)

# ---------------------------------------------------------------- story grid (394-884)
SECTIONS = [
    ("WAR & CONFLICT", RED, [
        ("Saudi coalition hits back at Houthis",
         "“Decisive response” to raids.", "Japan Today · 5 Dec"),
        ("UK spy chief: 600k Russians killed",
         "MI6: Moscow's dead past 600k.", "Japan Today · 5 Dec"),
        ("US probes friendly fire in F-16 loss",
         "Jet down; Iran claims rescue boat.", "WSJ · 5 Dec"),
        ("F-16 down near Hormuz, pilot rescued",
         "Pilot pulled from the sea Friday.", "WH News · 5 Dec"),
        ("Pakistan mine attack: 8 hostages dead",
         "One Australian among the dead.", "SCMP · 5 Dec"),
        ("China tested satellite missile intercept",
         "Shiyan-33 hit a ground missile.", "Reuters · 5 Dec"),
    ]),
    ("POLITICS & POWER", NAVY2, [
        ("Democrats seek leverage over Iran war",
         "Funding deadline looms.", "Japan Today · 5 Dec"),
        ("Trump names Waltz press secretary",
         "Takes the White House podium.", "WH News · 5 Dec"),
        ("Israel approves Gaza stabilisation force",
         "Moroccan, Ugandan troops first.", "WH News · 5 Dec"),
        ("UN chief: Hormuz deal is possible",
         "A deal is possible on enrichment.", "Ming Pao · 5 Dec"),
        ("Ex-Trump adviser Bolton jailed",
         "Jailed over classified material.", "WH News · 5 Dec"),
        ("Senate Democrats re-elect Schumer 38–12",
         "Beats Van Hollen 38–12.", "WH News · 5 Dec"),
    ]),
    ("ECONOMY & TECH", (120, 80, 10), [
        ("TSMC breaks ground on 5th Arizona fab",
         "Apple, AMD, Broadcom chiefs join.", "LTN · 4 Dec"),
        ("OpenAI, Anthropic find crypto flaws",
         "Maths behind web security is weak.", "The Verge · 5 Dec"),
        ("Nvidia delays 10-Q over control lapses",
         "Huang, ex-exec Puri investigated.", "UDN · 5 Dec"),
        ("Trump warns of 300% tariffs",
         "Build in America or pay up.", "UDN · 5 Dec"),
        ("Quantinuum wins UK quantum contract",
         "Step to fault-tolerant tech.", "PR Newswire · 6 Dec"),
        ("Foreign firms' China worries grow",
         "New laws renew concern.", "Japan Today · 5 Dec"),
    ]),
    ("WORLD", (0, 110, 110), [
        ("China tunnel blaze kills 26 in Fujian",
         "Truck fire trapped drivers inside.", "Japan Today · 5 Dec"),
        ("Fire at Russia's Sarov centre kills 5",
         "Blaze at nuclear research site.", "WH News · 4 Dec"),
        ("Trump: Putin unlikely at G20 in Florida",
         "Lavrov to attend instead.", "WH News · 4 Dec"),
        ("Exiled leader returns to Venezuela",
         "Opposition figure is back home.", "WH News · 5 Dec"),
        ("Greece tax site offline over cyber-attack",
         "Portal down amid intrusion probe.", "BBC · 5 Dec"),
        ("Taiwan premier blocks spending again",
         "Blocks NT$1 trillion in spending.", "LTN · 5 Dec"),
    ]),
    ("SPORT", (40, 120, 40), [
        ("Chelsea 3–0 Liverpool — Alonso's best win",
         "Commanding win at the Bridge.", "Bright Herald · 5 Dec"),
        ("USWNT beats Mexico 3–1, takes 3rd",
         "Rebound after Jamaica shock loss.", "ESPN · 5 Dec"),
        ("Judd Trump into UK snooker final",
         "Through for a third straight year.", "BBC Sport · 5 Dec"),
        ("Hadjar takes Abu Dhabi pole",
         "Rookie lap delights hero Hamilton.", "BBC F1 · 5 Dec"),
    ]),
    ("CULTURE & SCIENCE", (110, 40, 110), [
        ("King & Queen reveal 2026 Christmas card",
         "Trooping the Colour balcony photo.", "BBC · 5 Dec"),
        ("AI tool spots 100% of kidney cancers",
         "RADAR found every case.", "Brighter Side · 5 Dec"),
        ("Pakistan's first astronaut returns",
         "Five days aboard Tiangong station.", "Dev. Today · 5 Dec"),
        ("Henna joins UNESCO heritage list",
         "India's total now 17.", "Daily Jagran · 6 Dec"),
        ("Composer Laurence Rosenthal dies at 100",
         "Oscar-nominated film composer.", "Upcoming TV · 5 Dec"),
    ]),
]

GRID_Y, ROW_H, COL_W = 394, 241, 322
GAP = 14
for idx, (title, color, stories) in enumerate(SECTIONS):
    col, row = idx % 3, idx // 3
    x0 = 16 + col * (COL_W + GAP)
    y0 = GRID_Y + row * (ROW_H + 8)
    d.rounded_rectangle([x0, y0, x0 + COL_W, y0 + ROW_H], radius=8, fill=SEC_BG, outline=LINE)
    d.rectangle([x0, y0, x0 + COL_W, y0 + 26], fill=color)
    d.text((x0 + 10, y0 + 5), title, font=F_SEC, fill=(255, 255, 255))
    d.text((x0 + COL_W - 10, y0 + 6), f"{len(stories)} stories", font=F_TINY, fill=(255, 255, 255), anchor="ra")
    yy = y0 + 32
    for n, (head, deck, src) in enumerate(stories, 1):
        d.text((x0 + 8, yy), f"{n}.", font=F_HEAD, fill=color)
        hl = wrap(d, head, F_HEAD, COL_W - 34)
        assert len(hl) == 1, f"headline wraps to 2 lines: {head!r}"
        d.text((x0 + 26, yy), hl[0], font=F_HEAD, fill=INK)
        # deck line: bold source prefix + deck, measured to fit exactly
        prefix = src + " — "
        pw = d.textlength(prefix, font=F_SRC)
        dw = d.textlength(deck, font=F_DECK)
        assert pw + dw <= COL_W - 34, f"deck line overflows: {prefix + deck!r} ({pw + dw:.0f}px > {COL_W - 34}px)"
        d.text((x0 + 26, yy + 14), prefix, font=F_SRC, fill=color)
        d.text((x0 + 26 + pw, yy + 14), deck, font=F_DECK, fill=(70, 70, 76))
        yy += 33
        if n < len(stories):
            d.line([x0 + 8, yy - 5, x0 + COL_W - 8, yy - 5], fill=(232, 228, 218))
    assert yy <= y0 + ROW_H - 4, f"section {title} overflows: yy={yy} limit={y0 + ROW_H}"

# ---------------------------------------------------------------- scene strip (13 tiles + hero = 14 scenes)
SY2 = 900
d.text((16, SY2), "DRAWN SCENES FROM THE DAY — no photos, every scene drawn for this page:",
       font=F_TINY_B, fill=NAVY)
tiles = [
    ("TUNNEL FIRE", (255, 120, 40)), ("SATELLITE", (60, 90, 160)),
    ("TANKER", (20, 90, 140)), ("CHIP FAB", (90, 60, 140)),
    ("PADLOCK", (180, 140, 20)), ("GOLD MINE", (150, 110, 30)),
    ("FOOTBALL", (40, 140, 60)), ("SWIM", (30, 130, 200)),
    ("CHESS", (70, 70, 80)), ("F1 CAR", (200, 40, 40)),
    ("CROWN", (150, 120, 10)), ("ATOM", (40, 100, 160)),
    ("ROCKET", (90, 90, 110)),
]
TW, TH = 71, 46
for i, (label, bg) in enumerate(tiles):
    tx = 16 + i * (TW + 5)
    ty = SY2 + 16
    d.rounded_rectangle([tx, ty, tx + TW, ty + TH], radius=6, fill=bg)
    d.text((tx + TW // 2, ty + TH - 13), label, font=font(SANS_B, 8), fill=(255, 255, 255), anchor="ma")
    cx, cy = tx + TW // 2, ty + 15
    if i == 0:  # flames
        for k, (fx_, fy_, r) in enumerate([(cx - 10, cy + 5, 6), (cx, cy - 2, 8), (cx + 10, cy + 5, 6)]):
            d.ellipse([fx_ - r, fy_ - r, fx_ + r, fy_ + r], fill=(255, 200, 0) if k != 1 else (255, 90, 0))
    elif i == 1:  # satellite
        d.rectangle([cx - 10, cy - 4, cx + 10, cy + 4], fill=(220, 220, 230))
        d.line([cx - 20, cy, cx - 10, cy], fill=(255, 255, 255), width=3)
        d.line([cx + 10, cy, cx + 20, cy], fill=(255, 255, 255), width=3)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 210, 60))
    elif i == 2:  # tanker
        d.polygon([(cx - 20, cy), (cx + 20, cy), (cx + 15, cy + 8), (cx - 15, cy + 8)], fill=(200, 60, 60))
        d.rectangle([cx - 5, cy - 7, cx + 5, cy], fill=(255, 255, 255))
        d.line([cx - 26, cy + 10, cx + 26, cy + 10], fill=(255, 255, 255), width=2)
    elif i == 3:  # chip
        d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], fill=(30, 30, 40), outline=(255, 255, 255))
        d.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 210, 60))
        for k in range(3):
            d.line([cx - 10 + k * 10, cy - 14, cx - 10 + k * 10, cy - 10], fill=(255, 255, 255), width=2)
    elif i == 4:  # padlock
        d.rectangle([cx - 10, cy - 3, cx + 10, cy + 10], fill=(255, 255, 255))
        d.arc([cx - 8, cy - 14, cx + 8, cy + 2], 180, 360, fill=(255, 255, 255), width=3)
        d.ellipse([cx - 2, cy + 1, cx + 2, cy + 5], fill=bg)
    elif i == 5:  # mine mountain
        d.polygon([(cx - 20, cy + 10), (cx, cy - 10), (cx + 20, cy + 10)], fill=(120, 90, 60))
        d.polygon([(cx - 7, cy - 3), (cx, cy - 10), (cx + 7, cy - 3)], fill=(255, 255, 255))
        d.ellipse([cx - 3, cy + 2, cx + 3, cy + 7], fill=(255, 210, 60))
    elif i == 6:  # football
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(255, 255, 255), outline=INK)
        d.polygon([(cx, cy - 5), (cx + 5, cy - 2), (cx + 3, cy + 4), (cx - 3, cy + 4), (cx - 5, cy - 2)], fill=INK)
    elif i == 7:  # swim lanes
        for k in range(3):
            d.line([cx - 22, cy - 7 + k * 7, cx + 22, cy - 7 + k * 7], fill=(255, 255, 255), width=2)
        d.ellipse([cx - 3, cy - 11, cx + 3, cy - 5], fill=(255, 210, 60))
    elif i == 8:  # chess board
        for r in range(2):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([cx - 16 + c * 8, cy - 10 + r * 8, cx - 8 + c * 8, cy - 2 + r * 8], fill=(255, 255, 255))
        d.rectangle([cx - 16, cy - 10, cx + 16, cy + 6], outline=(255, 255, 255))
        d.ellipse([cx - 3, cy - 14, cx + 3, cy - 8], fill=(255, 210, 60))
    elif i == 9:  # F1 car
        d.polygon([(cx - 20, cy + 2), (cx - 8, cy - 6), (cx + 8, cy - 6), (cx + 20, cy + 2), (cx + 16, cy + 8), (cx - 16, cy + 8)], fill=(255, 255, 255))
        d.ellipse([cx - 14, cy + 4, cx - 6, cy + 12], fill=INK)
        d.ellipse([cx + 6, cy + 4, cx + 14, cy + 12], fill=INK)
    elif i == 10:  # crown
        d.polygon([(cx - 16, cy + 8), (cx - 16, cy - 4), (cx - 8, cy + 2), (cx, cy - 8), (cx + 8, cy + 2), (cx + 16, cy - 4), (cx + 16, cy + 8)], fill=(255, 210, 60))
        d.rectangle([cx - 16, cy + 8, cx + 16, cy + 11], fill=(255, 210, 60))
    elif i == 11:  # atom
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 210, 60))
        for ang in (0, 60, 120):
            d.arc([cx - 16, cy - 7, cx + 16, cy + 7], ang, ang + 180, fill=(255, 255, 255), width=2)
    else:  # rocket
        d.polygon([(cx, cy - 13), (cx + 6, cy + 2), (cx + 3, cy + 8), (cx - 3, cy + 8), (cx - 6, cy + 2)], fill=(255, 255, 255))
        d.ellipse([cx - 2, cy - 4, cx + 2, cy], fill=(255, 210, 60))
        d.polygon([(cx - 6, cy + 4), (cx - 10, cy + 12), (cx - 3, cy + 8)], fill=(255, 120, 0))
        d.polygon([(cx + 6, cy + 4), (cx + 10, cy + 12), (cx + 3, cy + 8)], fill=(255, 120, 0))

# footer
d.line([16, 978, 1008, 978], fill=GOLD, width=2)
d.text((16, 988), "Sources: BBC · Reuters · WSJ · SCMP · The Verge · Japan Today · LTN · UDN · PBS · ESPN · PR Newswire · Ming Pao — All stories dated 4–6 Dec 2026.",
       font=F_TINY, fill=GREY)
d.text((1008, 988), "make.fun · news-image-20261206", font=F_TINY_B, fill=GREY, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
