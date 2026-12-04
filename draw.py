#!/usr/bin/env python3
"""Draw the Daily Globe front page for Friday 4 December 2026.

Fresh code written for news-image-20261204. Reads stories.json (verified
4 Dec 2026 stories) and renders entry.png, 1024x1024, deterministic:
no randomness, no clock, no network. Run: python3 draw.py
"""
import hashlib
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (248, 244, 233)
INK = (26, 26, 26)
RED = (176, 42, 30)
GREY = (120, 116, 108)
LIGHT = (232, 228, 218)
RULE = (190, 184, 172)
MAP_LAND = (214, 208, 194)
MAP_SEA = (233, 230, 222)
BLUE = (52, 84, 120)
GOLD = (186, 142, 46)

W, H = 1024, 1024
M = 28                      # outer margin
CW = W - 2 * M              # content width = 968


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 15)
F_SUB = font("DejaVuSans.ttf", 11)
F_NUM_V = font("DejaVuSerif-Bold.ttf", 26)
F_NUM_L = font("DejaVuSans.ttf", 8)
F_SEC = font("DejaVuSans-Bold.ttf", 11)
F_KICK = font("DejaVuSans-Bold.ttf", 9)
F_HERO_H = font("DejaVuSerif-Bold.ttf", 19)
F_HERO_D = font("DejaVuSans.ttf", 11)
F_CELL_H = font("DejaVuSans-Bold.ttf", 11)
F_CELL_D = font("DejaVuSans.ttf", 9)
F_CELL_K = font("DejaVuSans-Bold.ttf", 8)
F_FOOT = font("DejaVuSans-Bold.ttf", 11)
F_FOOT_S = font("DejaVuSans.ttf", 10)
F_PIN = font("DejaVuSans-Bold.ttf", 9)


def wrap(text, fnt, max_w):
    """Greedy wrap on words using real font metrics."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(text, fnt, max_w, max_lines, shrink_to=8):
    """Wrap text; shrink font until it fits in max_lines. Returns (lines, font)."""
    size = fnt.size
    while size >= shrink_to:
        f = ImageFont.truetype(fnt.path, size)
        lines = wrap(text, f, max_w)
        if len(lines) <= max_lines:
            return lines, f
        size -= 1
    f = ImageFont.truetype(fnt.path, shrink_to)
    return wrap(text, f, max_w)[:max_lines], f


def centre(draw, y, text, fnt, fill=INK, x0=M, x1=W - M):
    w = fnt.getlength(text)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- continents
# Coarse lon/lat outlines, equirectangular. Stylised, drawn from scratch.
NORTH_AMERICA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60),
                 (-135, 57), (-130, 54), (-125, 49), (-124, 42), (-120, 34),
                 (-114, 29), (-110, 24), (-105, 20), (-97, 16), (-94, 17),
                 (-90, 14), (-86, 12), (-83, 9), (-79, 9), (-81, 13),
                 (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-97, 26),
                 (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
                 (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44),
                 (-60, 47), (-55, 52), (-60, 55), (-65, 58), (-68, 58),
                 (-72, 62), (-78, 62), (-85, 66), (-92, 66), (-95, 69),
                 (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68),
                 (-168, 66)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68),
             (-22, 70), (-25, 74), (-30, 76), (-40, 78), (-58, 76),
             (-60, 74), (-58, 70), (-58, 64)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
                 (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
                 (-74, -50), (-70, -54), (-66, -55), (-65, -50), (-62, -41),
                 (-58, -35), (-52, -32), (-48, -28), (-41, -23), (-39, -17),
                 (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
                 (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12),
                 (-76, 10), (-79, 9)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
          (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, 0),
          (12, -5), (13, -10), (12, -17), (15, -27), (18, -33), (20, -35),
          (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -4),
          (46, -1), (51, 2), (51, 11), (48, 11), (44, 12), (43, 12),
          (40, 15), (38, 18), (37, 22), (35, 28), (34, 31), (32, 31),
          (30, 31), (25, 32), (20, 32), (15, 32), (11, 34), (10, 37),
          (6, 37), (-6, 35)]
EURASIA = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
           (-2, 50), (0, 51), (3, 53), (5, 53), (8, 57), (10, 59), (5, 60),
           (5, 62), (10, 64), (13, 66), (18, 69), (25, 71), (30, 70),
           (35, 68), (40, 68), (45, 68), (50, 69), (55, 68), (60, 69),
           (68, 73), (75, 73), (80, 73), (85, 75), (90, 75), (100, 76),
           (105, 77), (110, 74), (115, 73), (120, 73), (130, 72), (140, 72),
           (150, 70), (158, 69), (162, 66), (170, 67), (178, 65), (178, 62),
           (170, 60), (162, 60), (158, 59), (156, 52), (150, 59), (142, 59),
           (140, 54), (135, 44), (130, 42), (127, 40), (122, 38), (120, 32),
           (118, 25), (110, 20), (108, 18), (105, 10), (103, 8), (100, 8),
           (98, 10), (95, 16), (92, 21), (89, 22), (86, 20), (82, 17),
           (80, 13), (77, 8), (75, 10), (73, 16), (70, 20), (66, 25),
           (62, 25), (58, 25), (56, 26), (54, 26), (52, 28), (50, 29),
           (48, 30), (44, 29), (42, 27), (40, 25), (38, 20), (36, 18),
           (35, 15), (39, 21), (43, 22), (48, 24), (52, 26), (55, 29),
           (57, 26), (59, 22), (58, 20), (55, 17), (52, 15), (48, 14),
           (44, 13), (43, 12), (40, 15), (39, 18), (38, 22), (36, 27),
           (35, 31), (33, 31), (30, 36), (27, 37), (23, 36), (22, 37),
           (19, 40), (18, 40), (15, 40), (12, 44), (8, 44), (7, 44),
           (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37), (-10, 36)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (140, -17), (136, -15),
             (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
             (118, -20), (114, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51),
      (-3, 50), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 35), (140, 37),
         (141, 39), (141, 41), (143, 42), (145, 44), (142, 44), (140, 42),
         (138, 38), (136, 35), (133, 34), (130, 31)]
INDONESIA = [(95, 5), (98, 3), (100, 0), (102, -2), (104, -3), (106, -6),
             (108, -7), (110, -7), (112, -7), (114, -8), (116, -9),
             (118, -9), (120, -10), (122, -10), (124, -10), (126, -8),
             (128, -4), (130, -2), (132, -1), (134, -2), (136, -2),
             (138, -3), (140, -4), (141, -3), (138, 0), (135, 1), (132, 0),
             (130, 1), (128, 2), (126, 1), (124, 1), (122, 0), (120, 0),
             (118, 0), (116, 1), (114, 1), (112, 0), (110, -1), (108, 0),
             (106, 1), (104, 2), (102, 3), (100, 4), (98, 5), (95, 5)]
LAND = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
        AUSTRALIA, UK, JAPAN, INDONESIA]


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    return (x0 + (lon + 180.0) / 360.0 * w,
            y0 + (90.0 - lat) / 180.0 * h)


# ---------------------------------------------------------------- hero art
def art_train(draw, x, y, w, h):
    # Night departure: deep blue sky, moon, armoured train, rails.
    draw.rectangle([x, y, x + w, y + h], fill=(30, 44, 66))
    draw.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(240, 230, 190))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(20, 28, 42))
    for i in range(5):  # sleepers
        draw.line([x + 8 + i * (w - 16) / 4, y + h - 8,
                   x + 8 + i * (w - 16) / 4 + 14, y + h - 2], fill=(120, 116, 108), width=2)
    # locomotive + carriages
    bx, by, bw, bh = x + 18, y + h - 78, w - 36, 52
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(16, 16, 18))
    draw.rectangle([bx + bw - 62, by - 16, bx + bw, by + bh], fill=(16, 16, 18))
    for i in range(6):
        wx = bx + 12 + i * 34
        draw.rectangle([wx, by + 10, wx + 22, by + 26], fill=(245, 214, 110))
    draw.ellipse([bx + 8, by + bh - 2, bx + 22, by + bh + 12], fill=(40, 40, 44))
    draw.ellipse([bx + bw - 26, by + bh - 2, bx + bw - 12, by + bh + 12],
                 fill=(40, 40, 44))
    draw.text((x + 10, y + 8), "PYONGYANG → BEIJING", font=F_PIN,
              fill=(240, 230, 190))


def art_bank(draw, x, y, w, h):
    # Central bank facade: pediment, columns, steps, rupee disc.
    draw.rectangle([x, y, x + w, y + h], fill=(238, 230, 210))
    draw.polygon([(x + 20, y + 34), (x + w - 20, y + 34), (x + w / 2, y + 8)],
                 fill=RED)
    draw.rectangle([x + 16, y + 34, x + w - 16, y + 44], fill=INK)
    for i in range(5):
        cx = x + 34 + i * (w - 68) / 4
        draw.rectangle([cx - 7, y + 44, cx + 7, y + h - 34], fill=(90, 84, 74))
    draw.rectangle([x + 16, y + h - 34, x + w - 16, y + h - 28], fill=INK)
    draw.rectangle([x + 10, y + h - 26, x + w - 10, y + h - 20], fill=(150, 144, 132))
    draw.rectangle([x + 4, y + h - 18, x + w - 4, y + h - 12], fill=(120, 116, 108))
    draw.ellipse([x + w / 2 - 20, y + 52, x + w / 2 + 20, y + 92], fill=GOLD)
    draw.text((x + w / 2 - 8, y + 58), "₹", font=font("DejaVuSans-Bold.ttf", 26),
              fill=(255, 255, 255))


def art_tanker(draw, x, y, w, h):
    # Tanker at sea under a pale sun, with a boarding ladder.
    draw.rectangle([x, y, x + w, y + h], fill=(186, 208, 224))
    draw.ellipse([x + w - 58, y + 8, x + w - 18, y + 48], fill=(245, 236, 200))
    draw.rectangle([x, y + h - 44, x + w, y + h], fill=(52, 84, 120))
    for i in range(3):
        wy = y + h - 38 + i * 12
        draw.line([x, wy, x + w, wy], fill=(120, 150, 180), width=2)
    # hull + deck + bridge
    draw.polygon([(x + 16, y + h - 78), (x + w - 16, y + h - 78),
                  (x + w - 34, y + h - 44), (x + 34, y + h - 44)],
                 fill=(26, 26, 26))
    draw.rectangle([x + w - 74, y + h - 108, x + w - 34, y + h - 78],
                   fill=(176, 42, 30))
    draw.rectangle([x + w - 68, y + h - 100, x + w - 40, y + h - 92],
                   fill=(240, 240, 235))
    for i in range(4):
        draw.rectangle([x + 30 + i * 44, y + h - 74, x + 52 + i * 44, y + h - 62],
                       fill=(245, 245, 240))
    draw.text((x + 10, y + 8), "ARABIAN SEA · 1 DEC", font=F_PIN, fill=(26, 26, 26))


ART = {"train": art_train, "bank": art_bank, "tanker": art_tanker}


# ---------------------------------------------------------------- page
def main():
    with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    heroes = data["heroes"]
    numbers = data["numbers"]
    stories = data["stories"]
    timeline = data["timeline"]
    assert len(heroes) == 3, "need 3 heroes"
    assert len(numbers) == 6, "need 6 numbers"
    assert len(stories) == 24, "need 24 stories"
    assert len(timeline) >= 4, "need timeline items"

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    y = 22
    centre(d, y, "THE DAILY GLOBE", F_TITLE)
    y += 76
    d.line([M, y, W - M, y], fill=INK, width=3)
    y += 6
    centre(d, y, data["date_line"].upper() + "  ·  WORLD NEWS IN ONE IMAGE",
           F_DATE, fill=RED)
    y += 26
    d.line([M, y, W - M, y], fill=INK, width=1)

    # ---- numbers strip
    y += 8
    strip_h = 46
    bw = (CW - 5 * 6) / 6
    for i, num in enumerate(numbers):
        x0 = M + i * (bw + 6)
        d.rectangle([x0, y, x0 + bw, y + strip_h], outline=RULE, width=1)
        vlines, vf = fit(num["value"], F_NUM_V, bw - 12, 1)
        d.text((x0 + 6, y + 3), vlines[0], font=vf, fill=RED)
        llines = wrap(num["label"], F_NUM_L, bw - 12)
        ly = y + 28
        for ln in llines[:2]:
            d.text((x0 + 6, ly), ln, font=F_NUM_L, fill=GREY)
            ly += 9
    y += strip_h + 10

    # ---- heroes
    hw = (CW - 2 * 16) / 3
    hero_top = y
    art_h = 104
    for i, hero in enumerate(heroes):
        x0 = M + i * (hw + 16)
        d.rectangle([x0, y, x0 + hw, y + art_h], outline=RULE, width=1)
        ART[hero["art"]](d, x0, y, hw, art_h)
        ty = y + art_h + 6
        d.text((x0, ty), hero["kicker"], font=F_KICK, fill=RED)
        ty += 13
        hlines, hf = fit(hero["headline"], F_HERO_H, hw, 2)
        assert len(hlines) <= 2, "hero headline too long: %r" % hero["headline"]
        for ln in hlines:
            d.text((x0, ty), ln, font=hf, fill=INK)
            ty += hf.size + 2
        dlines, df = fit(hero["deck"], F_HERO_D, hw, 3)
        assert len(dlines) <= 3, "hero deck too long: %r" % hero["headline"]
        for ln in dlines:
            d.text((x0, ty), ln, font=df, fill=(64, 62, 58))
            ty += df.size + 3
    y = hero_top + art_h + 6 + 13 + 2 * (F_HERO_H.size + 2) + 3 * (F_HERO_D.size + 3) + 8

    # ---- map
    d.text((M, y), "THE DAY ON THE MAP", font=F_SEC, fill=INK)
    d.line([M + 150, y + 7, W - M, y + 7], fill=RULE, width=1)
    y += 18
    map_x, map_y, map_w, map_h = M, y, CW, 124
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=MAP_SEA,
                outline=RULE, width=1)
    for poly in LAND:
        pts = [lonlat_to_xy(lon, lat, map_x, map_y, map_w, map_h)
               for lon, lat in poly]
        d.polygon(pts, fill=MAP_LAND, outline=(170, 164, 150))
    # graticule
    for lon in range(-150, 181, 30):
        gx = map_x + (lon + 180) / 360 * map_w
        d.line([gx, map_y, gx, map_y + map_h], fill=(226, 222, 212), width=1)
    # pins: two-pass placement — labels first, dot only if label placed
    pins = []
    seen_places = set()
    for s in stories:
        if s.get("place") and s.get("lon") is not None and s.get("lat") is not None:
            if s["place"] in seen_places:
                continue  # one dot per place
            seen_places.add(s["place"])
            pins.append(s)
    # order: top of map first, then left to right
    pins.sort(key=lambda s: (lonlat_to_xy(s["lon"], s["lat"], map_x, map_y,
                                          map_w, map_h)[1],
                             lonlat_to_xy(s["lon"], s["lat"], map_x, map_y,
                                          map_w, map_h)[0]))
    placed = []  # (x0,y0,x1,y1) label boxes already used
    for s in pins:
        px, py = lonlat_to_xy(s["lon"], s["lat"], map_x, map_y, map_w, map_h)
        label = s["place"]
        lw = F_PIN.getlength(label) + 8
        lh = 13
        # candidate anchors: above-right, above-left, below-right, below-left
        cands = [(px + 5, py - lh - 4), (px - 5 - lw, py - lh - 4),
                 (px + 5, py + 5), (px - 5 - lw, py + 5)]
        chosen = None
        for cx, cy in cands:
            box = (cx, cy, cx + lw, cy + lh)
            if box[0] < map_x + 2 or box[2] > map_x + map_w - 2:
                continue
            if box[1] < map_y + 2 or box[3] > map_y + map_h - 2:
                continue
            if any(not (box[2] + 2 < o[0] or box[0] - 2 > o[2] or
                        box[3] + 2 < o[1] or box[1] - 2 > o[3])
                   for o in placed):
                continue
            chosen = box
            break
        if chosen is None:
            continue  # no room: skip pin entirely
        placed.append(chosen)
        d.rectangle([chosen[0], chosen[1], chosen[2], chosen[3]],
                    fill=(255, 255, 255), outline=RULE)
        d.text((chosen[0] + 4, chosen[1] + 1), label, font=F_PIN, fill=INK)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=(255, 255, 255))
    y = map_y + map_h + 12

    # ---- UTC timeline
    d.text((M, y), "THE DAY IN UTC", font=F_SEC, fill=INK)
    d.line([M + 130, y + 7, W - M, y + 7], fill=RULE, width=1)
    y += 20
    tl_x0, tl_x1 = M + 52, W - M - 8
    d.line([tl_x0, y + 4, tl_x1, y + 4], fill=INK, width=2)
    # 00:00 .. 12:00 ticks
    for h in range(0, 13, 2):
        tx = tl_x0 + (tl_x1 - tl_x0) * h / 12.0
        d.line([tx, y, tx, y + 8], fill=INK, width=2)
        lab = "%02d:00" % h
        d.text((tx - F_SUB.getlength(lab) / 2, y + 10), lab, font=F_SUB,
               fill=GREY)
    for item in timeline:
        hh, mm = item["utc"].split(":")
        frac = (int(hh) + int(mm) / 60.0) / 12.0
        if frac > 1.0:
            continue
        tx = tl_x0 + (tl_x1 - tl_x0) * frac
        d.ellipse([tx - 4, y, tx + 4, y + 8], fill=RED)
        lab = item["utc"]
        d.text((tx - F_SUB.getlength(lab) / 2, y - 13), lab, font=F_SUB,
               fill=RED)
    y += 26

    # ---- 24-story grid, 4 rows x 6
    d.text((M, y), "24 STORIES · ONE DAY", font=F_SEC, fill=INK)
    d.line([M + 170, y + 7, W - M, y + 7], fill=RULE, width=1)
    y += 18
    cols, rows = 6, 4
    gap = 6
    cell_w = (CW - (cols - 1) * gap) / cols
    grid_top = y
    grid_h = 322
    cell_h = (grid_h - (rows - 1) * gap) / rows
    for idx, s in enumerate(stories):
        r, c = divmod(idx, cols)
        x0 = M + c * (cell_w + gap)
        y0 = grid_top + r * (cell_h + gap)
        d.rectangle([x0, y0, x0 + cell_w, y0 + cell_h], outline=RULE, width=1)
        if s["id"].startswith("tbd"):
            d.text((x0 + 6, y0 + 6), "SWEEP SLOT", font=F_CELL_K, fill=GREY)
            continue
        ty = y0 + 5
        d.text((x0 + 6, ty), s["kicker"], font=F_CELL_K, fill=RED)
        ty += 12
        hlines, hf = fit(s["headline"], F_CELL_H, cell_w - 12, 2)
        assert len(hlines) <= 2, "cell headline too long: %r" % s["headline"]
        for ln in hlines:
            d.text((x0 + 6, ty), ln, font=hf, fill=INK)
            ty += hf.size + 2
        dlines, df = fit(s["deck"], F_CELL_D, cell_w - 12, 3)
        assert len(dlines) <= 3, "cell deck too long: %r" % s["headline"]
        for ln in dlines:
            d.text((x0 + 6, ty), ln, font=df, fill=(64, 62, 58))
            ty += df.size + 2
    y = grid_top + grid_h + 10

    # ---- footer: DATE CHECK
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 6
    d.text((M, y), "DATE CHECK — Every story above happened or was first "
                   "reported on Friday, 4 December 2026.",
           font=F_FOOT, fill=RED)
    y += 14
    d.text((M, y), "Checked to 12:00 UTC · 19:00 WIB. Events after that hour "
                   "are not in this picture.",
           font=F_FOOT_S, fill=GREY)
    y += 13
    d.text((M, y), "THE DAILY GLOBE · One day, one image · Sources: Reuters, "
                   "KCNA, USA TODAY, Sporting News, TechCrunch",
           font=F_FOOT_S, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert img.size == (1024, 1024), img.size
    assert size <= 1048576, "entry.png %d bytes > 1 MiB" % size
    with open(out, "rb") as fh:
        print("entry.png %d bytes sha256=%s" % (size, hashlib.sha256(fh.read()).hexdigest()))


if __name__ == "__main__":
    main()
