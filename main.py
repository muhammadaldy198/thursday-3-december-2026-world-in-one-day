#!/usr/bin/env python3
"""Thursday 3 December 2026 - the world in one day, one 1024x1024 image.

Drawn entirely with Pillow at 2x and downscaled for clean edges.
No network, deterministic output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = H = 1024 * S
CREAM = (247, 241, 227)
PAPER = (255, 253, 247)
INK = (20, 33, 61)
NAVY = (16, 42, 74)
RED = (193, 39, 45)
GOLD = (232, 163, 23)
TEAL = (14, 116, 120)
GREY = (86, 92, 104)
LINE = (205, 196, 175)

FONT_DIRS = [
    "/usr/share/fonts/truetype/liberation/",
    "/usr/share/fonts/truetype/dejavu/",
    "/usr/share/fonts/truetype/noto/",
]
SERIF_B = ["LiberationSerif-Bold.ttf", "DejaVuSerif-Bold.ttf", "NotoSerif-Bold.ttf"]
SERIF = ["LiberationSerif-Regular.ttf", "DejaVuSerif.ttf", "NotoSerif-Regular.ttf"]
SANS_B = ["LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf", "NotoSans-Bold.ttf"]
SANS = ["LiberationSans-Regular.ttf", "DejaVuSans.ttf", "NotoSans-Regular.ttf"]


def font(names, size):
    for d in FONT_DIRS:
        for n in names:
            p = d + n
            if os.path.exists(p):
                return ImageFont.truetype(p, int(size * S))
    return ImageFont.load_default()


def R(box):
    return [v * S for v in box]


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w * S or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill, leading):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x * S, y * S), ln, font=fnt, fill=fill)
        y += leading
    return y


def card(draw, x, y, w, h):
    draw.rounded_rectangle(R([x + 3, y + 4, x + w + 3, y + h + 4]), radius=10 * S,
                           fill=(228, 218, 196))
    draw.rounded_rectangle(R([x, y, x + w, y + h]), radius=10 * S,
                           fill=PAPER, outline=LINE, width=2 * S)


def kicker(draw, x, y, label, colour=RED):
    draw.rectangle(R([x, y + 2, x + 22, y + 7]), fill=colour)
    draw.text(((x + 29) * S, y * S), label, font=font(SANS_B, 14), fill=colour)


def scene_kyiv(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(168, 196, 220))
    for i in range(5):  # apartment blocks behind
        bx = x + 14 + i * (w - 40) / 5
        d.rectangle(R([bx, y + 26, bx + 62, y + h - 30]), fill=(122, 142, 168))
        for r in range(3):
            for c in range(3):
                d.rectangle(R([bx + 8 + c * 18, y + 36 + r * 20,
                               bx + 18 + c * 18, y + 46 + r * 20]), fill=(222, 232, 242))
    d.rectangle(R([x, y + h - 30, x + w, y + h]), fill=(70, 76, 88))       # street
    d.rectangle(R([x + 60, y + h - 62, x + w - 150, y + h - 30]), fill=(238, 234, 222))  # mall
    for c in range(9):
        d.rectangle(R([x + 78 + c * 42, y + h - 52, x + 104 + c * 42, y + h - 38]),
                    fill=(96, 140, 175))
    d.rectangle(R([x + 60, y + h - 76, x + w - 150, y + h - 62]), fill=NAVY)
    d.text(((x + 76) * S, (y + h - 75) * S), "OASIS MALL · OBOLON",
           font=font(SANS_B, 15), fill=(255, 255, 255))
    cx, cy = x + w - 118, y + 46                                            # blast
    for r, col in [(38, (90, 90, 96)), (30, (240, 120, 30)), (20, (250, 190, 40)), (11, (255, 240, 200))]:
        d.ellipse(R([cx - r, cy - r, cx + r, cy + r]), fill=col)
    for dx, dy, r in [(-52, -18, 17), (-30, -32, 13), (40, -26, 15), (56, -4, 12)]:
        d.ellipse(R([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r]), fill=(105, 108, 115))
    d.rectangle(R([x + 250, y + h - 58, x + 364, y + h - 30]), fill=RED)  # fire truck
    d.rectangle(R([x + 342, y + h - 74, x + 364, y + h - 30]), fill=(160, 30, 36))
    for wx in (x + 272, x + 338):
        d.ellipse(R([wx, y + h - 38, wx + 22, y + h - 16]), fill=(30, 30, 34))
    d.line(R([x + 356, y + h - 66, cx - 24, cy + 22]), fill=(180, 220, 245), width=5 * S)


def scene_climate(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(24, 32, 58))
    base = y + h - 26
    heights = [14, 20, 28, 38, 48, 58]
    cols = [(70, 130, 190), (80, 150, 180), (110, 170, 140), (220, 190, 70), (240, 130, 45), RED]
    bw = 29
    for i, (hh, col) in enumerate(zip(heights, cols)):
        bx = x + 176 + i * bw
        d.rounded_rectangle(R([bx, base - hh, bx + bw - 8, base]), radius=4 * S, fill=col)
    line_y = base - 52
    for xx in range(int(x + 168), int(x + w - 14), 18):
        d.line(R([xx, line_y, xx + 10, line_y]), fill=(255, 255, 255), width=3 * S)
    d.text(((x + 24) * S, (y + 10) * S), "+2.05°C", font=font(SERIF_B, 42), fill=(255, 214, 90))
    d.text(((x + 26) * S, (base + 4) * S), "NOVEMBER 2026 · FIRST MONTH PAST 2°C",
           font=font(SANS_B, 13), fill=(200, 212, 232))


def scene_india(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(252, 238, 214))
    cx = x + w / 2
    d.pieslice(R([cx - 46, y + 4, cx + 46, y + 52]), 180, 360, fill=(196, 120, 60))
    d.rectangle(R([cx - 4, y + 2, cx + 4, y + 14]), fill=(150, 88, 40))
    for i in range(9):
        cxp = x + 34 + i * (w - 68) / 8
        d.rectangle(R([cxp - 5, y + 32, cxp + 5, y + h - 16]), fill=(205, 170, 125))
    d.rectangle(R([x + 16, y + h - 16, x + w - 16, y + h - 8]), fill=(196, 120, 60))
    d.text(((x + 18) * S, (y + 10) * S), "543", font=font(SERIF_B, 26), fill=GREY)
    d.text(((x + w - 78) * S, (y + 10) * S), "850", font=font(SERIF_B, 30), fill=RED)


def scene_nepal(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(206, 224, 238))
    for px, ph in [(0.16, 34), (0.40, 46), (0.64, 39), (0.86, 30)]:
        mx = x + w * px
        d.polygon([((mx - 46) * S, (y + h - 22) * S), (mx * S, (y + h - 22 - ph) * S),
                   ((mx + 46) * S, (y + h - 22) * S)], fill=(96, 122, 152))
        d.polygon([((mx - 16) * S, (y + h - 22 - ph + 18) * S), (mx * S, (y + h - 22 - ph) * S),
                   ((mx + 16) * S, (y + h - 22 - ph + 18) * S)], fill=(255, 255, 255))
    d.rectangle(R([x, y + h - 22, x + w, y + h]), fill=(70, 130, 170))
    for i in range(7):
        wx = x + 22 + i * (w - 44) / 6
        d.arc(R([wx - 16, y + h - 20, wx + 16, y + h - 4]), 180, 360,
              fill=(220, 240, 250), width=3 * S)


def scene_chip(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(18, 44, 40))
    cx, cy, r = x + w / 2, y + h / 2, 22
    for i in range(7):
        off = -r + 8 + i * (2 * r - 16) / 6
        d.line(R([cx + off, cy - r - 9, cx + off, cy - r]), fill=GOLD, width=4 * S)
        d.line(R([cx + off, cy + r, cx + off, cy + r + 9]), fill=GOLD, width=4 * S)
        d.line(R([cx - r - 9, cy + off, cx - r, cy + off]), fill=GOLD, width=4 * S)
        d.line(R([cx + r, cy + off, cx + r + 9, cy + off]), fill=GOLD, width=4 * S)
    d.rounded_rectangle(R([cx - r, cy - r, cx + r, cy + r]), radius=6 * S,
                        fill=(24, 90, 70), outline=GOLD, width=3 * S)
    d.text(((cx - 16) * S, (cy - 13) * S), "AI", font=font(SANS_B, 24), fill=(255, 255, 255))
    d.line(R([x + 26, cy, cx - r - 22, cy]), fill=RED, width=5 * S)
    d.polygon([((cx - r - 22) * S, cy * S), ((cx - r - 40) * S, (cy - 10) * S),
               ((cx - r - 40) * S, (cy + 10) * S)], fill=RED)
    d.text(((x + 20) * S, (y + 8) * S), "TO CHINA", font=font(SANS_B, 14), fill=(255, 190, 180))


def scene_gaza(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(178, 198, 214))
    for i in range(14):
        rx = x + 12 + i * (w - 24) / 13
        d.line(R([rx, y + 6, rx - 7, y + 26]), fill=(90, 130, 170), width=3 * S)
    for tx, tw, col in [(12, 72, (238, 224, 192)), (82, 62, (205, 222, 238)), (142, 66, (238, 224, 192))]:
        d.polygon([((x + tx) * S, (y + h - 18) * S), ((x + tx + tw / 2) * S, (y + 14) * S),
                   ((x + tx + tw) * S, (y + h - 18) * S)], fill=col, outline=(84, 96, 114), width=3 * S)
    d.rectangle(R([x, y + h - 20, x + w, y + h]), fill=(84, 128, 164))
    for i in range(6):
        wx = x + 20 + i * (w - 40) / 5
        d.arc(R([wx - 15, y + h - 18, wx + 15, y + h - 2]), 180, 360,
              fill=(225, 242, 252), width=3 * S)


def scene_train(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(216, 232, 216))
    d.rectangle(R([x + 16, y + 19, x + w - 16, y + h - 18]), fill=(34, 96, 58))
    d.rectangle(R([x + 16, y + 19, x + w - 16, y + 25]), fill=(24, 70, 42))
    for i in range(6):
        wx = x + 30 + i * (w - 72) / 5
        d.rounded_rectangle(R([wx, y + 27, wx + 24, y + h - 22]), radius=3 * S, fill=(232, 240, 200))
    d.line(R([x + 8, y + h - 18, x + w - 8, y + h - 18]), fill=(70, 70, 70), width=4 * S)
    for i in range(9):
        tx = x + 16 + i * (w - 32) / 8
        d.line(R([tx, y + h - 24, tx, y + h - 12]), fill=(110, 90, 70), width=4 * S)
    d.text(((x + 24) * S, (y + 4) * S), "TIANJIN → HOME", font=font(SANS_B, 12), fill=(24, 70, 42))


def scene_ethiopia(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(250, 244, 224))
    for i, col in enumerate([(28, 140, 70), GOLD, RED]):
        d.rectangle(R([x + 18, y + 10 + i * 13, x + 92, y + 23 + i * 13]), fill=col)
    d.line(R([x + 18, y + 8, x + 18, y + h - 14]), fill=(90, 80, 60), width=4 * S)
    for i in range(5):
        cxp = x + 122 + i * 20
        d.rectangle(R([cxp, y + 28, cxp + 9, y + h - 16]), fill=(198, 176, 140))
    d.polygon([((x + 112) * S, (y + 30) * S), ((x + 166) * S, (y + 12) * S),
               ((x + 220) * S, (y + 30) * S)], fill=(196, 170, 130))
    d.rectangle(R([x + 108, y + h - 16, x + 224, y + h - 9]), fill=(196, 170, 130))


def scene_clipper(d, x, y, w, h):
    d.rounded_rectangle(R([x, y, x + w, y + h]), radius=8 * S, fill=(10, 18, 44))
    for sx, sy in [(24, 14), (70, 30), (150, 12), (196, 34), (110, 20), (40, 48)]:
        d.ellipse(R([x + sx, y + sy, x + sx + 4, y + sy + 4]), fill=(255, 255, 255))
    d.ellipse(R([x + 30, y + 12, x + 74, y + 56]), fill=(58, 120, 200))       # Earth
    d.ellipse(R([x + 42, y + 24, x + 64, y + 40]), fill=(70, 170, 110))
    d.arc(R([x + 6, y + 4, x + w - 30, y + h + 26]), 300, 80, fill=GOLD, width=3 * S)
    d.rectangle(R([x + 152, y + 30, x + 176, y + 48]), fill=(230, 230, 235))      # craft
    d.rectangle(R([x + 118, y + 34, x + 150, y + 44]), fill=(90, 140, 210))
    d.rectangle(R([x + 178, y + 34, x + 210, y + 44]), fill=(90, 140, 210))
    d.ellipse(R([x + w - 42, y + 10, x + w - 14, y + 38]), fill=(222, 180, 130))  # Jupiter
    d.line(R([x + w - 42, y + 24, x + w - 14, y + 24]), fill=(190, 130, 90), width=4 * S)


def story(d, x, y, w, h, scene, img_h, kick, head, deck, head_size, deck_size, source):
    card(d, x, y, w, h)
    scene(d, x + 10, y + 10, w - 20, img_h)
    ty = y + img_h + 18
    kicker(d, x + 14, ty, kick)
    sf = font(SANS_B, 12)
    d.text(((x + w - 14) * S - d.textlength(source, font=sf), ty * S), source, font=sf, fill=GREY)
    ty += 23
    ty = text_block(d, x + 14, ty, head, font(SERIF_B, head_size), w - 28, INK, head_size + 5)
    ty += 3
    ty = text_block(d, x + 14, ty, deck, font(SANS, deck_size), w - 28, (52, 58, 70), deck_size + 6)
    return ty


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 28
    # Masthead
    d.text((M * S, 22 * S), "THE WORLD IN ONE DAY", font=font(SANS_B, 19), fill=RED)
    right = "15 STORIES · 6 CONTINENTS"
    d.text(((1024 - M) * S - d.textlength(right, font=font(SANS_B, 19)), 22 * S),
           right, font=font(SANS_B, 19), fill=NAVY)
    d.text((M * S, 48 * S), "Thursday 3 December 2026", font=font(SERIF_B, 58), fill=INK)
    d.rectangle(R([M, 114, 1024 - M, 120]), fill=RED)
    d.rectangle(R([M, 123, 1024 - M, 126]), fill=INK)

    # Lead row
    story(d, M, 138, 592, 258, scene_kyiv, 90, "UKRAINE · WAR",
          "Russian strike hits Kyiv mall, killing at least four",
          "Hit minutes after an all-clear, on the third straight day of "
          "daytime strikes on the capital; dozens hurt.",
          32, 18, "3 DEC · AP · REUTERS")
    story(d, 632, 138, 364, 258, scene_climate, 90, "CLIMATE",
          "November: first month past 2°C",
          "Strongest El Niño on record; 49m more face acute hunger.",
          29, 18, "3 DEC · COPERNICUS · WMO")

    # Second row
    story(d, M, 408, 316, 230, scene_india, 62, "INDIA",
          "India votes to grow parliament to 850 seats",
          "Upper house 177–65; a third of seats for women, maps redrawn by 2029.",
          25, 17, "3 DEC · REUTERS · BBC")
    story(d, 356, 408, 316, 230, scene_nepal, 62, "NEPAL",
          "3,915 flood-missing declared dead",
          "August glacier-flood toll passes 5,000; families can now claim certificates.",
          25, 17, "3 DEC · AP · REUTERS")
    story(d, 684, 408, 312, 230, scene_chip, 62, "US · TECH",
          "Nvidia chief admits chips smuggled to China",
          "Huang tells senators Nvidia-chip computers were diverted to China.",
          25, 17, "3 DEC · US SENATE")

    # Third row
    story(d, M, 650, 234, 202, scene_gaza, 52, "GAZA",
          "Storm floods 20,000+ tents",
          "A five-year-old drowned; 4,902 families hit at 67 sites.",
          22, 16, "3 DEC · UN · AFP")
    story(d, 274, 650, 234, 202, scene_train, 52, "N. KOREA",
          "Kim ends China visit by train",
          "Toured Tianjin port; Xi pledged deeper ties.",
          22, 16, "3 DEC · AP")
    story(d, 520, 650, 234, 202, scene_ethiopia, 52, "ETHIOPIA",
          "Ethiopia votes for a presidency",
          "Abiy Ahmed to become president in 2027.",
          22, 16, "3 DEC · REUTERS")
    story(d, 766, 650, 230, 202, scene_clipper, 52, "SPACE",
          "Europa Clipper swings past Earth",
          "Passed ~3,200 km off Africa toward Europa.",
          22, 16, "3 DEC · NASA")

    # Also strip
    d.rounded_rectangle(R([M, 864, 1024 - M, 996]), radius=10 * S, fill=NAVY)
    d.text(((M + 16) * S, 876 * S), "ALSO ON THURSDAY 3 DECEMBER",
           font=font(SANS_B, 17), fill=(255, 214, 90))
    items = [
        ("US ECONOMY", "Jobless claims 181,000 — lowest since 1969"),
        ("EUROPE", "EU ministers agree to curb Russian visas"),
        ("DR CONGO", "Rebels force 1,725 to flee into Burundi"),
        ("BRAZIL", "Sweeping security law enacted"),
        ("AUSTRALIA", "M5.3 quake shakes Queensland coast"),
        ("SAUDI ARABIA", "Houthi debris hits Riyadh tower; 4 hurt"),
    ]
    for i, (label, txt) in enumerate(items):
        col, row = i % 2, i // 2
        x = M + 16 + col * 484
        y = 906 + row * 30
        d.text((x * S, y * S), label, font=font(SANS_B, 15), fill=(140, 190, 235))
        d.text(((x + 128) * S, y * S), txt, font=font(SANS, 17.5), fill=(255, 255, 255))

    out = img.resize((1024, 1024), Image.LANCZOS)
    dest = os.environ.get("ENTRY_OUT") or "/output/entry.png"
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    out.save(dest, "PNG", optimize=True)
    print(dest)


if __name__ == "__main__":
    main()
