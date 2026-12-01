#!/usr/bin/env python3
"""Render the news-image-20261130 broadsheet entry v3 (1024x1024 PNG).

Iteration targets from the 3-3 blind-gate loss: ~15+ illustrated dispatch
cards, a why-it-matters line on every main card, richer scene illustrations,
and a stronger numbered-pin world map. Story set and date discipline are
unchanged: 48 stories all dated Mon 30 Nov 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_C = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
SANS_CB = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"

def F(p, s): return ImageFont.truetype(p, s)

BG = (247, 243, 233); INK = (24, 26, 34); RED = (176, 32, 40); NAVY = (18, 38, 74)
TEAL = (10, 110, 110); GOLD = (176, 120, 20); GREY = (90, 92, 100); LINE = (190, 182, 160)
CARD = (255, 253, 247); WHY = (120, 60, 20)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def para(x, y, s, font, width, fill=INK, lh=None, max_lines=4):
    lh = lh or int(font.size * 1.18)
    for ln in wrap(s, font, width)[:max_lines]:
        text(x, y, ln, font, fill); y += lh
    return y

def badge(x, y, s, color):
    f = F(SANS_CB, 10); w = d.textlength(s, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], 3, fill=color)
    text(x + 5, y + 1, s, f, (255, 255, 255))
    return x + w

# ---- header ----
d.rectangle([0, 0, W, 22], fill=NAVY)
text(10, 4, "THE WORLD IN ONE DAY", F(SANS_CB, 13), (255, 255, 255))
text(W - 10, 4, "48 STORIES · 14 REGIONS · ALL HAPPENED OR FIRST REPORTED MON 30 NOV 2026", F(SANS_CB, 12), (255, 220, 120), "ra")
text(W // 2, 24, "Monday 30 November 2026", F(SERIF_B, 42), NAVY, "ma")
text(W // 2, 70, "Sánchez quits after Spain's right wins · Duterte pleads not guilty · Sindarov stuns Gukesh again", F(SERIF, 15), RED, "ma")

# ---- stats band ----
stats = [("184", "PP+Vox seats of 350"), ("4–2", "Sindarov leads Gukesh"), ("M6.8", "Chiapas quake, 145 km deep"),
         ("139", "drones in overnight attack"), ("−18.7%", "Brent's November fall"), ("5 yrs", "Sarkozy term upheld")]
y0 = 94
d.line([8, y0, W - 8, y0], fill=LINE, width=1)
for i, (n, lab) in enumerate(stats):
    x = 14 + i * 168
    text(x + 78, y0 + 3, n, F(SERIF_B, 25), RED if i % 2 == 0 else NAVY, "ma")
    text(x + 78, y0 + 33, lab, F(SANS_C, 11), GREY, "ma")
    if i: d.line([x - 6, y0 + 3, x - 6, y0 + 44], fill=LINE)
d.line([8, y0 + 50, W - 8, y0 + 50], fill=LINE)

# ---- timeline ----
text(10, y0 + 54, "MONDAY IN UTC", F(SANS_CB, 12), NAVY)
text(120, y0 + 54, "09:00 Duterte trial opens · 12:00 Sweden PM vote · 13:35 Chiapas M6.8 · 15:00 Chess Game 6 · 17:00 Estonia crossings shut · 20:22 Brent settles", F(SANS_C, 12), INK)

# ---- richer scene painters (deterministic, stdlib+PIL only) ----
def sky(x, y, w, h, top, bot):
    steps = 8
    for i in range(steps):
        c = tuple(int(top[k] + (bot[k] - top[k]) * i / (steps - 1)) for k in range(3))
        d.rectangle([x, y + i * h // steps, x + w, y + (i + 1) * h // steps + 1], fill=c)

def sun(x, y, w, h, cxr=0.82, cyr=0.3, r=7, c=(250, 200, 80)):
    cx, cy = x + int(w * cxr), y + int(h * cyr)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)

def skyline(x, y, w, h, c, seed=(0.25, 0.5, 0.35, 0.6, 0.3, 0.45)):
    bw = w // len(seed)
    for i, f in enumerate(seed):
        bh = int(h * f)
        d.rectangle([x + i * bw + 2, y + h - bh, x + (i + 1) * bw - 2, y + h], fill=c)
        for wy in range(y + h - bh + 4, y + h - 4, 7):
            d.rectangle([x + i * bw + 5, wy, x + i * bw + 8, wy + 3], fill=(250, 230, 150))

def crowd(x, y, w, h, n=6, c=(30, 34, 54)):
    for i in range(n):
        px = x + 12 + i * (w - 24) // max(n - 1, 1)
        py = y + h - 16 - (i % 2) * 3
        d.ellipse([px - 3, py - 8, px + 3, py - 2], fill=c)
        d.rectangle([px - 3, py - 2, px + 3, py + 6], fill=c)

def sc_seats(x, y, w, h):
    sky(x, y, w, h, (250, 238, 210), (240, 222, 180))
    segs = [("PP 132", 132, (20, 80, 160)), ("Vox 52", 52, (60, 160, 80)), ("PSOE 116", 116, RED), ("Others 50", 50, (150, 150, 150))]
    xx = x + 70
    for lab, n, c in segs:
        ww = int((w - 140) * n / 350)
        d.rectangle([xx, y + 12, xx + ww, y + 30], fill=c)
        text(xx + ww // 2, y + 15, lab, F(SANS_CB, 11), (255, 255, 255), "ma")
        xx += ww
    d.line([x + 70 + int((w - 140) * 176 / 350), y + 8, x + 70 + int((w - 140) * 176 / 350), y + 34], fill=INK, width=2)
    text(x + w // 2, y + 34, "PP + Vox = 184 of 350 · majority 176 (line)", F(SANS_CB, 12), NAVY, "ma")

def sc_court(x, y, w, h):
    sky(x, y, w, h, (34, 40, 66), (22, 26, 44))
    cx = x + w // 2
    d.polygon([(cx - 40, y + 12), (cx + 40, y + 12), (cx, y + 3)], fill=(200, 170, 110))
    for i in range(5): d.rectangle([cx - 36 + i * 16, y + 14, cx - 30 + i * 16, y + h - 10], fill=(235, 228, 205))
    d.rectangle([cx - 42, y + h - 10, cx + 42, y + h - 5], fill=(200, 170, 110))
    # scales overlay right
    sx = x + w - 30
    d.line([sx, y + 8, sx, y + 30], fill=GOLD, width=2)
    d.line([sx - 12, y + 12, sx + 12, y + 12], fill=GOLD, width=2)
    d.arc([sx - 18, y + 18, sx - 6, y + 28], 0, 180, fill=GOLD, width=2)
    d.arc([sx + 6, y + 18, sx + 18, y + 28], 0, 180, fill=GOLD, width=2)

def sc_drones(x, y, w, h):
    sky(x, y, w, h, (14, 20, 42), (30, 38, 66))
    d.ellipse([x + w - 26, y + 4, x + w - 12, y + 18], fill=(230, 230, 215))
    for i in range(8):
        px, py = x + 14 + i * (w - 40) // 7, y + 8 + (i % 3) * 9
        d.line([px - 6, py, px + 6, py], fill=(200, 210, 230), width=2)
        d.line([px, py - 4, px, py + 4], fill=(200, 210, 230), width=2)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(240, 120, 90))
    skyline(x, y, w, h, (24, 30, 52), (0.3, 0.45, 0.25, 0.5, 0.35, 0.4))

def sc_quake(x, y, w, h):
    sky(x, y, w, h, (245, 236, 212), (238, 224, 190))
    sun(x, y, w, h, 0.12, 0.25, 6)
    # cracked ground
    d.polygon([(x, y + h - 12), (x + w // 3, y + h - 16), (x + w // 2, y + h - 8), (x + 2 * w // 3, y + h - 15), (x + w, y + h - 10), (x + w, y + h), (x, y + h)], fill=(150, 120, 80))
    pts = [(x + 4, y + h // 2)]
    for i in range(1, 12): pts.append((x + 4 + i * (w - 8) // 11, y + h // 2 + (12 if i % 2 else -12) * (1 if 3 < i < 9 else 0.3)))
    d.line(pts, fill=RED, width=3)
    text(x + w - 8, y + 4, "M6.8", F(SANS_CB, 14), RED, "ra")

def sc_gavel(x, y, w, h):
    sky(x, y, w, h, (84, 62, 46), (64, 46, 34))
    cx = x + w // 2
    d.rectangle([cx - 44, y + 8, cx + 44, y + h - 12], fill=(96, 74, 54))
    d.line([cx - 26, y + 30, cx + 8, y + 10], fill=(225, 195, 145), width=5)
    d.rectangle([cx + 2, y + 5, cx + 24, y + 17], fill=(225, 195, 145))
    d.rectangle([cx - 32, y + h - 11, cx + 32, y + h - 5], fill=(225, 195, 145))
    text(x + w - 8, y + 4, "5 YRS", F(SANS_CB, 12), (250, 220, 150), "ra")

def sc_chess(x, y, w, h):
    for r in range(4):
        for c in range(8):
            d.rectangle([x + c * w // 8, y + r * h // 4, x + (c + 1) * w // 8, y + (r + 1) * h // 4],
                        fill=(240, 234, 214) if (r + c) % 2 else (90, 70, 50))
    # knight silhouette
    cx, cy = x + w // 3, y + h // 2
    d.polygon([(cx - 8, cy + 12), (cx - 4, cy - 8), (cx + 4, cy - 14), (cx + 8, cy - 6), (cx + 4, cy + 2), (cx + 8, cy + 12)], fill=(30, 30, 36))
    text(x + w - 8, y + 4, "4–2", F(SANS_CB, 15), RED, "ra")

def sc_chart(x, y, w, h, down=True):
    sky(x, y, w, h, (250, 248, 240), (242, 240, 228))
    for gy in range(1, 4): d.line([x + 4, y + gy * h // 4, x + w - 4, y + gy * h // 4], fill=(220, 216, 200))
    pts = [(x + 6 + i * (w - 12) // 7, y + 8 + (i * (h - 16) // 7 if down else (7 - i) * (h - 16) // 7)) for i in range(8)]
    d.line(pts, fill=RED if down else TEAL, width=3)
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex - 8, ey - 2), (ex - 2, ey - 8)], fill=RED if down else TEAL)

def sc_train(x, y, w, h):
    sky(x, y, w, h, (190, 215, 235), (215, 232, 245))
    sun(x, y, w, h, 0.1, 0.25, 6)
    d.rectangle([x + 12, y + 18, x + w - 26, y + 36], fill=(40, 90, 60))
    d.polygon([(x + w - 26, y + 18), (x + w - 10, y + 27), (x + w - 26, y + 36)], fill=(40, 90, 60))
    for i in range(5): d.rectangle([x + 18 + i * (w - 56) // 5, y + 22, x + 28 + i * (w - 56) // 5, y + 30], fill=(255, 240, 180))
    d.line([x + 4, y + 42, x + w - 4, y + 42], fill=INK, width=2)
    for i in range(6): d.line([x + 8 + i * (w - 16) // 6, y + 40, x + 8 + i * (w - 16) // 6, y + 44], fill=INK, width=2)

def sc_flag(x, y, w, h, c1, c2):
    sky(x, y, w, h, (225, 236, 248), (240, 246, 252))
    d.rectangle([x + w // 2 - 28, y + 6, x + w // 2 - 24, y + h - 4], fill=(90, 90, 90))
    d.rectangle([x + w // 2 - 24, y + 8, x + w // 2 + 30, y + 32], fill=c1)
    d.rectangle([x + w // 2 - 24, y + 18, x + w // 2 + 30, y + 22], fill=c2)
    d.rectangle([x + w // 2 - 8, y + 8, x + w // 2 - 4, y + 32], fill=c2)
    crowd(x, y, w, h, 5)

def sc_oil(x, y, w, h):
    sky(x, y, w, h, (250, 248, 240), (240, 236, 222))
    for i in range(3):
        bx = x + 14 + i * (w - 44) // 3
        d.rectangle([bx, y + 12, bx + 20, y + h - 6], fill=(30, 30, 36))
        d.line([bx, y + 22, bx + 20, y + 22], fill=GOLD, width=2)
        d.line([bx, y + h - 14, bx + 20, y + h - 14], fill=GOLD, width=2)
    pts = [(x + w - 52 + i * 6, y + 8 + i * 3) for i in range(8)]
    d.line(pts, fill=RED, width=3)
    text(x + w - 8, y + 4, "−18.7%", F(SANS_CB, 13), RED, "ra")

def sc_bus(x, y, w, h):
    sky(x, y, w, h, (215, 228, 240), (232, 240, 246))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 120, 120))
    d.rectangle([x + 14, y + 14, x + w - 14, y + 38], fill=(205, 125, 45))
    for i in range(4): d.rectangle([x + 20 + i * (w - 48) // 4, y + 18, x + 32 + i * (w - 48) // 4, y + 28], fill=(240, 248, 255))
    d.ellipse([x + 24, y + 34, x + 38, y + 48], fill=INK); d.ellipse([x + w - 38, y + 34, x + w - 24, y + 48], fill=INK)
    d.line([x + w - 30, y + 10, x + w - 18, y + 20], fill=RED, width=3)

def sc_gate(x, y, w, h):
    sky(x, y, w, h, (205, 224, 240), (226, 238, 248))
    for i in range(5): d.rectangle([x + 12 + i * (w - 24) // 5, y + 8, x + 17 + i * (w - 24) // 5, y + h - 6], fill=NAVY)
    d.line([x + 8, y + h - 8, x + w - 8, y + 10], fill=RED, width=3)
    d.rectangle([x + w - 34, y + 4, x + w - 8, y + 16], fill=RED)
    text(x + w - 21, y + 6, "DEC 1", F(SANS_CB, 8), (255, 255, 255), "ma")

def sc_rocket(x, y, w, h):
    sky(x, y, w, h, (12, 18, 42), (24, 32, 64))
    for (sx, sy) in [(0.15, 0.3), (0.3, 0.15), (0.7, 0.2), (0.85, 0.4), (0.6, 0.6)]:
        px, py = x + int(w * sx), y + int(h * sy)
        d.ellipse([px - 1, py - 1, px + 1, py + 1], fill=(240, 240, 220))
    cx = x + w // 2
    d.polygon([(cx - 8, y + 32), (cx + 8, y + 32), (cx + 5, y + 12), (cx, y + 4), (cx - 5, y + 12)], fill=(235, 238, 245))
    d.ellipse([cx - 3, y + 14, cx + 3, y + 20], fill=(90, 160, 220))
    d.polygon([(cx - 5, y + 34), (cx + 5, y + 34), (cx, y + 46)], fill=(240, 160, 60))
    d.ellipse([x + 8, y + h - 14, x + 40, y + h + 6], fill=(70, 130, 200))

def sc_factory(x, y, w, h):
    sky(x, y, w, h, (235, 238, 240), (245, 246, 246))
    d.rectangle([x + 14, y + 22, x + w - 30, y + h - 6], fill=(120, 130, 140))
    d.polygon([(x + 14, y + 22), (x + 40, y + 12), (x + 66, y + 22), (x + 92, y + 12), (x + w - 30, y + 22)], fill=(100, 110, 120))
    d.rectangle([x + w - 26, y + 6, x + w - 18, y + 24], fill=(90, 100, 110))
    d.ellipse([x + w - 30, y + 0, x + w - 14, y + 8], fill=(200, 200, 200))
    text(x + 8, y + 4, "PMI 49.4", F(SANS_CB, 12), RED)

def sc_trophy(x, y, w, h):
    sky(x, y, w, h, (250, 242, 210), (245, 232, 190))
    cx = x + w // 2
    d.polygon([(cx - 14, y + 8), (cx + 14, y + 8), (cx + 10, y + 26), (cx - 10, y + 26)], fill=GOLD)
    d.arc([cx - 22, y + 8, cx - 8, y + 22], 90, 270, fill=GOLD, width=3)
    d.arc([cx + 8, y + 8, cx + 22, y + 22], 270, 90, fill=GOLD, width=3)
    d.rectangle([cx - 3, y + 26, cx + 3, y + 34], fill=GOLD)
    d.rectangle([cx - 12, y + 34, cx + 12, y + 39], fill=(90, 70, 40))
    crowd(x, y, w, h, 6, (60, 90, 60))

# ---- card with why-it-matters ----
def card(x, y, w, h, num, tag, tagc, place, head, body, why, src, scene, sh=46):
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1, fill=CARD)
    scene(x + 1, y + 1, w - 2, sh)
    d.ellipse([x + 4, y + 4, x + 22, y + 22], fill=NAVY)
    text(x + 13, y + 6, str(num), F(SANS_CB, 12), (255, 255, 255), "ma")
    badge(x + w - d.textlength(tag, font=F(SANS_CB, 10)) - 12, y + 4, tag, tagc)
    yy = y + sh + 4
    text(x + 6, yy, place, F(SANS_CB, 10), RED); yy += 13
    yy = para(x + 6, yy, head, F(SERIF_B, 14), w - 12, INK, 16, 3)
    yy = para(x + 6, yy + 1, body, F(SANS_C, 11), w - 12, (45, 47, 55), 13, 2)
    yy = para(x + 6, yy + 1, "Why it matters: " + why, F(SANS_C, 10), w - 12, WHY, 12, 2)
    text(x + 6, y + h - 13, src, F(SANS_C, 9), GREY)

# ---- lead + map row ----
ly = y0 + 72
card(8, ly, 500, 152, 1, "OFFICIAL", TEAL, "MADRID · EUROPE · POLITICS",
     "Spain's right takes power; Sánchez quits as Socialist leader",
     "PP 132 + Vox 52 = 184 of 350 seats clears the 176 majority. Sánchez resigned Monday as PSOE chief, staying caretaker PM.",
     "ends 8 years of Socialist rule and puts the far right in government.",
     "Reuters · AP · El País — Mon", sc_seats, sh=48)

# stronger world map: continent polygons (equirectangular-ish, schematic but shaped)
mx, my, mw, mh = 516, ly, 500, 152
d.rectangle([mx, my, mx + mw, my + mh], outline=LINE, fill=(232, 240, 246))
text(mx + 8, my + 4, "WHERE IT HAPPENED", F(SANS_CB, 12), NAVY)
text(mx + mw - 8, my + 4, "pins = picture numbers", F(SANS_C, 10), GREY, "ra")
def land(pts): d.polygon([(mx + px, my + py) for px, py in pts], fill=(178, 198, 158), outline=(150, 170, 132))
land([(18, 38), (60, 28), (105, 32), (128, 48), (118, 66), (96, 72), (88, 88), (70, 96), (58, 82), (40, 78), (24, 62)])  # N America
land([(72, 100), (96, 96), (108, 110), (100, 132), (84, 140), (72, 122)])  # S America
land([(196, 34), (232, 28), (258, 36), (252, 52), (232, 58), (214, 54), (200, 46)])  # Europe
land([(206, 64), (240, 60), (262, 74), (258, 104), (240, 124), (222, 118), (208, 92)])  # Africa
land([(262, 32), (340, 26), (420, 34), (448, 52), (430, 72), (396, 84), (372, 78), (350, 96), (330, 84), (300, 66), (272, 50)])  # Asia
land([(392, 108), (436, 104), (452, 120), (438, 136), (404, 134), (390, 122)])  # Australia
pins = {1: (212, 50), 2: (222, 42), 3: (262, 48), 4: (86, 84), 5: (216, 44), 6: (228, 46), 7: (398, 58), 8: (388, 52),
        9: (234, 34), 10: (208, 40), 11: (330, 76), 12: (252, 38), 13: (356, 40), 14: (374, 62), 15: (222, 88)}
for n, (px, py) in pins.items():
    d.ellipse([mx + px - 8, my + py - 8, mx + px + 8, my + py + 8], fill=RED, outline=(255, 255, 255))
    text(mx + px, my + py - 6, str(n), F(SANS_CB, 10), (255, 255, 255), "ma")
text(mx + 8, my + mh - 15, "1 Madrid 2 Hague 3 Kyiv 4 Chiapas 5 Paris 6 Geneva 7 Seoul 8 Pyongyang 9 Stockholm 10 London 11 Satna 12 Narva 13 Tiangong 14 Beijing 15 Accra", F(SANS_C, 8), GREY)

# ---- grid: 15 illustrated cards, 5 cols x 3 rows ----
cards = [
    (2, "OFFICIAL", TEAL, "THE HAGUE · JUSTICE", "Duterte pleads not guilty as ICC trial opens",
     "Ex-president, 81, denied 3 counts; verdict unlikely before 2028.",
     "first ICC trial of an ex-Asian leader.", "ICC · AP · Reuters — Mon 10:00", sc_court),
    (3, "OFFICIAL", TEAL, "KYIV · UKRAINE WAR", "Russia hits energy sites in six regions",
     "139 drones overnight, 104 downed; outages in 9 regions, 1 dead, 10+ hurt.",
     "winter grid pressure grows as strikes widen.", "Reuters · UA Air Force — Mon", sc_drones),
    (4, "OFFICIAL", TEAL, "CHIAPAS · MEXICO · QUAKE", "M6.8 quake rocks southern Mexico",
     "13:35 GMT near Nuevo Mexico, 145 km deep; Pemex halted units, no major damage.",
     "depth spared cities, but energy sites paused.", "USGS · Reuters · AP — Mon", sc_quake),
    (5, "OFFICIAL", TEAL, "PARIS · FRANCE · JUSTICE", "Sarkozy's 5-year term upheld in Libya case",
     "Conspiracy conviction kept, €100k fine; no custody order, free pending appeal.",
     "a former president stays convicted on appeal track.", "Reuters · AP — Mon", sc_gavel),
    (6, "OFFICIAL", TEAL, "GENEVA · CHESS", "Sindarov stuns Gukesh in 25 moves, leads 4–2",
     "Exchange sacrifice with Black wins Game 6; second straight win. Game 7 Wednesday.",
     "the champion must win twice to survive.", "Chess.com · FIDE — Mon", sc_chess),
    (7, "OFFICIAL", TEAL, "SEOUL · S. KOREA · BUDGET", "Budget panel misses deadline",
     "No deal on Future Response Fund; bill auto-refers to plenary Dec 1.",
     "spending fight moves to a floor vote.", "Yonhap · Seoul Econ. Daily — Mon", lambda x, y, w, h: sc_chart(x, y, w, h, True)),
    (8, "OFFICIAL", TEAL, "PYONGYANG · DIPLOMACY", "Kim to make first state visit to China",
     "Announced Monday; train leaves Mon, summit with Xi, home Dec 3.",
     "signals a warmer Beijing–Pyongyang axis.", "Xinhua · KCNA · Reuters — Mon", sc_train),
    (9, "OFFICIAL", TEAL, "STOCKHOLM · SWEDEN", "Kristersson wins second term",
     "After 78 days: Riksdag vote 127–158–63; minority holds 136 of 349 seats.",
     "ends a 78-day government deadlock.", "Reuters · AP · SVT — Mon", lambda x, y, w, h: sc_flag(x, y, w, h, (0, 90, 160), (240, 200, 40))),
    (10, "OFFICIAL", TEAL, "LONDON · ENERGY", "Oil posts first monthly loss since June",
     "Brent settled $95.66, down 18.68% in November; WTI fell about 19%.",
     "cheaper crude eases inflation pressure.", "Reuters · Dow Jones — Mon", sc_oil),
    (11, "OFFICIAL", TEAL, "SATNA · INDIA · CRASH", "Truck overturns onto bus, killing 26",
     "Gravel dumper hit a bus on NH-39 at 10:30 local; 12 injured, payments announced.",
     "renews scrutiny of highway freight safety.", "AP · PTI · IANS — Mon", sc_bus),
    (12, "OFFICIAL", TEAL, "NARVA · ESTONIA · BORDER", "Last crossings before Russia border shuts",
     "All five checkpoints close Dec 1 for 6+ months after alleged arson plot.",
     "Europe's eastern frontier hardens further.", "Reuters · ERR — Mon", sc_gate),
    (13, "REPORTED", GOLD, "TIANGONG · SPACE", "Pakistan's first astronaut returns home",
     "Five-day Tiangong mission ends with safe landing before dawn Monday.",
     "a new space partner joins China's station.", "Xinhua · Reuters — Mon", sc_rocket),
    (14, "OFFICIAL", TEAL, "BEIJING · CHINA · ECONOMY", "Factory activity shrinks again in November",
     "Official PMI 49.4 stays below 50; orders weak despite stimulus pledges.",
     "recovery hopes rest on consumer demand.", "NBS · Reuters — Mon", sc_factory),
    (15, "REPORTED", GOLD, "ACCRA · GHANA · SPORT", "Ghana wins Amputee Football World Cup",
     "Ghana lifted the trophy Monday, capping an unbeaten run in the tournament.",
     "a landmark title for African para-sport.", "Reports — Mon", sc_trophy),
    (16, "OFFICIAL", TEAL, "BERLIN · GERMANY · ECONOMY", "Inflation eases to 2.6% in November",
     "Destatis flash estimate slows; energy prices fell, services stayed sticky.",
     "gives the ECB room to hold rates steady.", "Destatis · Reuters — Mon", lambda x, y, w, h: sc_chart(x, y, w, h, True)),
]
gy = ly + 158
cw, chh = 200, 160
for i, c in enumerate(cards):
    x = 8 + (i % 5) * (cw + 4); y = gy + (i // 5) * (chh + 5)
    card(x, y, cw, chh, *c)

# ---- briefs: remaining 32 dated stories ----
by = gy + 3 * (chh + 5) + 2
text(10, by, "ALSO ON MONDAY 30 NOVEMBER — 32 MORE DATED STORIES", F(SANS_CB, 13), NAVY)
text(W - 10, by, "HOW SURE: OFFICIAL = authority's own word · REPORTED = wire named · CLAIM = one side, labelled", F(SANS_C, 9), GREY, "ra")
briefs = [
    "Canada Q3 GDP grows 2.2% annualised (StatsCan)", "Portugal Q3 growth 2.4%, below hopes (INE)",
    "Houthis send peace proposal via Oman (reports)", "Iraq weighs suspending OPEC membership (reports)",
    "Lebanon arrests ex-Syrian general for France (reports)", "Pakistan PM Sharif begins Russia visit (reports)",
    "Taiwan condemns China coast guard activity (Taipei)", "Japan and UAE deepen defence ties (reports)",
    "Ghana banks hit by cyberattack, limits set (BoG)", "Niger targets Chinese oil firms in revenue row (reports)",
    "Senegal president floats dissolving parliament (reports)", "Chile holds 14 French athletes over site damage (reports)",
    "Argentina picks Israeli artillery system (reports)", "ICC's 125 members meet amid US sanctions (ICC)",
    "Meta to simplify EU content reporting (EU)", "Greek ministries targeted by cyberattacks (reports)",
    "UK probes pensions-system cyber disruption (reports)", "Winter storms batter Romania and Bulgaria (reports)",
    "Cyber Monday caps holiday shopping weekend (US)", "US Congress faces funding deadlines (reports)",
    "Trump reaffirms NATO pledge to Poland (reports)", "Poland gives €1.76M to Ukraine energy fund (Kyiv)",
    "72% of Ukrainians back referendum on land (poll)", "Russia extends gas supply deal with Türkiye (reports)",
    "Iran rial sinks to record low (reports)", "Germany condemns attack on journalists in West Bank (Berlin)",
    "Dangote Refinery raises $2B+ (business reports)", "Bolivia deploys military as strikes begin (reports)",
    "BoJ's Ueda keeps December options open (Reuters)", "Türkiye Investor Day draws funds to London (reports)",
    "EU data centres strain power grids (reports)", "UK actors demand AI likeness protections (reports)",
]
colw = (W - 24) // 3
for i, b in enumerate(briefs):
    x = 10 + (i // 11) * colw; y = by + 17 + (i % 11) * 11
    text(x, y, f"{i + 17}", F(SANS_CB, 9), RED)
    text(x + 20, y, b, F(SANS_C, 9), INK)

# ---- date check ----
dy = by + 17 + 11 * 11 + 3
d.rectangle([8, dy, W - 8, dy + 30], outline=RED, width=1, fill=(255, 250, 240))
text(14, dy + 3, "DATE CHECK  Every story above happened, or was first reported, on Monday 30 November 2026 (local date).", F(SANS_CB, 11), RED)
text(14, dy + 17, "Left out as Sunday 29 Nov news: Spain's election day itself · Gaza force approval · Congo Ebola toll release · Myanmar school-bus crash · Hormuz mine claims.", F(SANS_C, 10), INK)
text(10, H - 13, "Sources: Reuters · AP · Xinhua · Yonhap · USGS · ICC · FIDE · NBS · Destatis · StatsCan. Scenes are drawn illustrations, not photographs. Counts cover only stories on this page.", F(SANS_C, 9), GREY)

import os
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png", optimize=True)
print("saved")
