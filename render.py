"""Render the 3 December 2026 news image (champion layout: fewer, tagged,
sourced stories; credibility devices over volume)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont
import news_data as nd

W, H = 2200, 3260
PAPER = (247, 243, 234)
INK = (20, 24, 29)
FAINT = (92, 98, 106)
RED = (179, 53, 44)
BLUE = (38, 84, 124)
GREEN = (44, 110, 72)
GOLD = (166, 124, 32)
RULE = (196, 188, 168)
CHIP = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": GOLD}

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 96)
F_SUB = font("DejaVuSans-Bold.ttf", 30)
F_LEAD = font("DejaVuSerif-Bold.ttf", 56)
F_FEAT = font("DejaVuSerif-Bold.ttf", 29)
F_BODY = font("DejaVuSans.ttf", 24)
F_BODY_S = font("DejaVuSans.ttf", 21)
F_WHY = font("DejaVuSerif.ttf", 22)
F_BRIEF = font("DejaVuSans.ttf", 23)
F_BRIEF_R = font("DejaVuSans-Bold.ttf", 23)
F_SMALL = font("DejaVuSans.ttf", 20)
F_TINY = font("DejaVuSans.ttf", 17)
F_CHIP = font("DejaVuSans-Bold.ttf", 19)
F_SEC = font("DejaVuSans-Bold.ttf", 34)

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            t = (cur + " " + word).strip()
            if dr.textlength(t, font=fnt) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines

def text(x, y, s, fnt, fill=INK, gap=6):
    for line in wrap(s, fnt, W - x - 40) if False else [s]:
        dr.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y

def para(x, y, s, fnt, width, fill=INK, gap=7):
    for line in wrap(s, fnt, width):
        dr.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y

def chip(x, y, tag):
    w = dr.textlength(tag, font=F_CHIP) + 22
    dr.rounded_rectangle([x, y, x + w, y + 30], 6, fill=CHIP[tag])
    dr.text((x + 11, y + 4), tag, font=F_CHIP, fill=(255, 255, 255))
    return x + w + 12

# ---------- masthead ----------
dr.rectangle([0, 0, W, 8], fill=RED)
y = 34
dr.text((60, y), "THE DAILY PICTURE", font=F_SUB, fill=RED)
dr.text((W - 60 - dr.textlength("EST. 2026 · INDEPENDENT", font=F_TINY), y + 6),
        "EST. 2026 · INDEPENDENT", font=F_TINY, fill=FAINT)
y += 52
dr.text((60, y), "THE WORLD ON THURSDAY", font=F_TITLE, fill=INK)
y += 118
dr.line([60, y, W - 60, y], fill=INK, width=3)
y += 14
sub = "3 DECEMBER 2026 · ONE IMAGE · 31 STORIES · EVERY ITEM HAPPENED OR WAS FIRST REPORTED TODAY"
dr.text((60, y), sub, font=F_SUB, fill=INK)
y += 44
dr.line([60, y, W - 60, y], fill=RULE, width=2)
y += 22

# ---------- lead + map ----------
lead_x, lead_w = 60, 1330
cx = chip(lead_x, y, nd.LEAD["tag"])
dr.text((cx, y + 3), nd.LEAD["region"] + " · LEAD STORY", font=F_CHIP, fill=FAINT)
y += 44
y = para(lead_x, y, nd.LEAD["headline"], F_LEAD, lead_w)
y += 4
y = para(lead_x, y, nd.LEAD["body"], F_BODY, lead_w)
y += 6
dr.rectangle([lead_x, y, lead_x + lead_w, y + 64], fill=(238, 231, 214))
y = para(lead_x + 16, y + 10, "WHY IT MATTERS — " + nd.LEAD["why"], F_WHY, lead_w - 32, fill=(60, 52, 30))
y += 12
dr.text((lead_x, y), "Sources: " + nd.LEAD["src"], font=F_TINY, fill=FAINT)
lead_bottom = y + 26

# dotted world map, right of the lead (90 x 30 grid, lon -180..180, lat 78..-57)
LAND = [
"                                                                                          ",
"      ooooo                                                                               ",
"   ooooooooooo      o                                            ooooooooooooooooooooo  ",
"  oooooooooooooo ooooo         oo    o    oooooooooooooooooooooooooooooooooooooooooooooooo ",
"   ooooooooooooooooooooo      ooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo  ",
"    oooooooooooooooooooo       oooooooooooooooooooooooooooooooooooooooooooooooooooooooo   ",
"     oooooooooooooooooo         ooooooooooooooooooooooooooooooooooooooooooooooooooooo     ",
"      ooooooooooooooo            ooooooooooooooooooooooooooooooooooooooooooooooooo        ",
"       ooooooooooooo              oooooooooooooooooooooooooooooooooooooooooooo            ",
"        oooooooooo                 ooooooooooooooooooooooooooooooooooooooooo            ",
"         oooooooo                   ooooooooooooooooooooooooooooooooooooo                 ",
"          oooooo                     oooooooooooooooooooooooooooooooooo                   ",
"           ooooo                      oooooooooooooooooooooooooooooooo                    ",
"            oooo                       oooooooooooooooooooooooooooooo                     ",
"            ooooo                       oooooooooooooooooooooooooooo                      ",
"             ooooo                       oooooooooooooooooooooooooo                       ",
"             oooooo                       ooooooooooooooooooooooooo                       ",
"              ooooo                        ooooooooooooooooooooooo                        ",
"              ooooo                         ooooooooooooooooooooo                         ",
"               oooo                          ooooooooooooooooooo                          ",
"               oooo                           ooooooooooooooooo                           ",
"                oo                             ooooooooooooooo                            ",
"                oo                              ooooooooooooo                             ",
"                o                                ooooooooooo                              ",
"                o                                 ooooooooo                               ",
"                o                                  ooooooo                                ",
"                o                                   ooooo                                 ",
"                o                                    ooo                                  ",
"                o                                     o                                   ",
"                o                                                                             ",
]
MAP_X, MAP_Y, MAP_W = 1450, 292, 690
MAP_H = 30 * (MAP_W / 90.0) * 1.02
cell = MAP_W / 90.0
for r, row in enumerate(LAND):
    for c, ch in enumerate(row):
        if ch == "o":
            x0 = MAP_X + c * cell
            y0 = MAP_Y + r * (MAP_H / 30.0)
            dr.ellipse([x0, y0, x0 + 3.2, y0 + 3.2], fill=(168, 160, 140))
def marker(lon, lat, label, dx=10):
    x = MAP_X + (lon + 180) / 360.0 * MAP_W
    yy = MAP_Y + (78 - lat) / 135.0 * MAP_H
    dr.ellipse([x - 6, yy - 6, x + 6, yy + 6], fill=RED)
    if label:
        dr.text((x + dx, yy - 10), label, font=F_TINY, fill=INK)
for lon, lat, lab, dx in [(30.5, 50.4, "Kyiv", 10), (116.4, 39.9, "Beijing", 10),
                          (85.3, 27.7, "", 10), (46.7, 24.6, "", 10),
                          (127.0, 37.6, "", 10), (3.4, 6.5, "Lagos", 10),
                          (149.1, -35.3, "Canberra", -70), (-77.0, 38.9, "Washington", 10),
                          (-75.7, 45.4, "", -52), (-0.1, 51.5, "London", -52),
                          (35.2, 31.8, "", 10)]:
    marker(lon, lat, lab, dx)
dr.text((MAP_X, MAP_Y + MAP_H + 14), "WHERE TODAY HAPPENED - the day's datelines", font=F_TINY, fill=FAINT)

y = max(lead_bottom, MAP_Y + MAP_H + 60) + 14
dr.line([60, y, W - 60, y], fill=RULE, width=2)
y += 20

# ---------- features, two columns ----------
col_w = (W - 120 - 50) // 2
col_x = [60, 60 + col_w + 50]
col_y = [y, y]
for i, f in enumerate(nd.FEATURES):
    c = i % 2
    x, yy = col_x[c], col_y[c]
    cx = chip(x, yy, f["tag"])
    dr.text((cx, yy + 3), f["region"], font=F_CHIP, fill=FAINT)
    yy += 40
    yy = para(x, yy, f["headline"], F_FEAT, col_w)
    yy += 2
    yy = para(x, yy, f["body"], F_BODY_S, col_w)
    yy += 2
    yy = para(x, yy, "Why it matters: " + f["why"], F_WHY, col_w, fill=(60, 52, 30))
    dr.text((x, yy), "Sources: " + f["src"], font=F_TINY, fill=FAINT)
    yy += 30
    col_y[c] = yy
y = max(col_y) + 6
dr.line([60, y, W - 60, y], fill=RULE, width=2)
y += 18

# ---------- in brief ----------
dr.text((60, y), "IN BRIEF", font=F_SEC, fill=INK)
counts = {}
for it in [nd.LEAD] + nd.FEATURES:
    counts[it["region"]] = counts.get(it["region"], 0) + 1
for reg, _ in nd.BRIEFS:
    counts[reg] = counts.get(reg, 0) + 1
strip = " · ".join(f"{r} {counts[r]}" for r in nd.REGION_ORDER if r in counts)
dr.text((60 + dr.textlength("IN BRIEF", font=F_SEC) + 30, y + 8), strip, font=F_SMALL, fill=FAINT)
y += 52
half = (len(nd.BRIEFS) + 1) // 2
col_y = [y, y]
for i, (reg, line) in enumerate(nd.BRIEFS):
    c = 0 if i < half else 1
    x, yy = col_x[c], col_y[c]
    dr.text((x, yy), reg, font=F_BRIEF_R, fill=RED)
    rw = dr.textlength(reg + "  ", font=F_BRIEF_R)
    yy = para(x + rw, yy, line, F_BRIEF, col_w - rw)
    col_y[c] = yy + 8
y = max(col_y) + 8
dr.line([60, y, W - 60, y], fill=RULE, width=2)
y += 18

# ---------- bottom: day order / how sure / date check ----------
third = (W - 120 - 80) // 3
bx = [60, 60 + third + 40, 60 + 2 * (third + 40)]
dr.text((bx[0], y), "THE DAY IN ORDER", font=F_SUB, fill=INK)
dr.text((bx[1], y), "HOW SURE ARE WE?", font=F_SUB, fill=INK)
dr.text((bx[2], y), "DATE CHECK", font=F_SUB, fill=INK)
yy = y + 44
for i, (h, s) in enumerate(nd.DAY_ORDER):
    t = para(bx[0], yy, h, F_BRIEF_R, third)
    t = para(bx[0], t, s, F_SMALL, third, fill=(50, 54, 60))
    yy = t + 10
leg = [
    ("CONFIRMED", "Two or more independent reports agree on the facts."),
    ("OFFICIAL", "An authority's own statement, ruling or data release."),
    ("REPORTED", "One credible report; not yet corroborated. Read it as such."),
]
yy2 = y + 44
for tag, s in leg:
    cx = chip(bx[1], yy2, tag)
    yy2 = para(bx[1], yy2 + 34, s, F_SMALL, third, fill=(50, 54, 60)) + 8
yy3 = y + 44
for line in nd.DATE_CHECK:
    yy3 = para(bx[2], yy3, line, F_SMALL, third, fill=(50, 54, 60)) + 8
y = max(yy, yy2, yy3) + 10
dr.line([60, y, W - 60, y], fill=INK, width=3)
y += 12
dr.text((60, y), "Compiled on 3 December 2026 from dated reports of the day. Figures are as reported by the sources named; where reports differ, the difference is flagged on the page.", font=F_TINY, fill=FAINT)

img.save("/home/hatch/workspace/makefun/news-image-20261203-build/entry.png")
print("saved", img.size)
