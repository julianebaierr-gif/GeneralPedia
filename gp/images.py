"""Hand-built graphics for GeneralPedia (no AI images, no stock photos).

featured(): the article's cover image (flat illustration: category colour, a simple icon, the title).
figure():   diagrams used inside articles, declared in the article body as
            <!--FIG kind | Title | data | caption-->
kinds:
  steps     data "First step;Second step;..."
  facts     data "Label=Value;Label=Value"
  bars      data "Label=12.5;Label=30|unit"     (numbers are drawn to scale)
  compare   data "Left heading=a,b,c;Right heading=d,e,f"
  timeline  data "1939=Released;1956=First TV showing"
  checklist data "Item;Item;Item"
"""
VERSION = "2"
import math
import os

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "C:/Windows/Fonts/"
_cache = {}


def F(bold, size):
    key = (bold, size)
    if key not in _cache:
        name = "segoeuib.ttf" if bold else "segoeui.ttf"
        for cand in [os.path.join(FONT_DIR, name), "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
            if os.path.exists(cand):
                _cache[key] = ImageFont.truetype(cand, size)
                break
        else:
            _cache[key] = ImageFont.load_default()
    return _cache[key]


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(c, other, t):
    return tuple(int(c[i] + (other[i] - c[i]) * t) for i in range(3))


def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ icons
# Each icon is drawn in a 200x200 box with origin (x, y), stroke colour c, fill colour f.
def _icon(d, name, x, y, c, f):
    W = 9

    def L(*pts, w=W):
        d.line([(x + a, y + b) for a, b in pts], fill=c, width=w, joint="curve")

    def R(a, b, cc, dd, r=14, fill=None, w=W):
        d.rounded_rectangle([x + a, y + b, x + cc, y + dd], radius=r, outline=c, width=w, fill=fill)

    def E(a, b, cc, dd, fill=None, w=W):
        d.ellipse([x + a, y + b, x + cc, y + dd], outline=c, width=w, fill=fill)

    if name == "car":
        d.polygon([(x + 45, y + 95), (x + 70, y + 55), (x + 135, y + 55), (x + 160, y + 95)], fill=f, outline=c)
        L((45, 95), (70, 55), (135, 55), (160, 95))
        R(20, 95, 180, 140, r=18, fill=f)
        E(40, 120, 80, 160, fill=c)
        E(120, 120, 160, 160, fill=c)
        L((100, 58), (100, 95), w=6)
    elif name == "tire":
        E(30, 30, 170, 170, fill=f, w=14)
        E(70, 70, 130, 130, w=10)
        for i in range(6):
            a = i * math.pi / 3
            L((100 + 30 * math.cos(a), 100 + 30 * math.sin(a)), (100 + 62 * math.cos(a), 100 + 62 * math.sin(a)), w=6)
    elif name == "coin":
        E(30, 30, 170, 170, fill=f, w=10)
        d.text((x + 100, y + 100), "$", font=F(True, 92), fill=c, anchor="mm")
    elif name == "card":
        R(20, 50, 180, 150, r=14, fill=f)
        d.rectangle([x + 20, y + 72, x + 180, y + 92], fill=c)
        R(40, 112, 90, 132, r=4, w=5)
    elif name == "shield":
        d.polygon([(x + 100, y + 25), (x + 165, y + 50), (x + 155, y + 120), (x + 100, y + 175), (x + 45, y + 120), (x + 35, y + 50)], fill=f, outline=c, width=W)
        L((70, 100), (92, 122), (135, 78), w=10)
    elif name == "receipt":
        d.polygon([(x + 50, y + 25), (x + 150, y + 25), (x + 150, y + 175), (x + 130, y + 162), (x + 110, y + 175), (x + 90, y + 162), (x + 70, y + 175), (x + 50, y + 162)], fill=f, outline=c, width=W)
        for yy in (60, 90, 120):
            L((70, yy), (130, yy), w=7)
    elif name == "scale":
        L((100, 35), (100, 165))
        L((50, 60), (150, 60))
        L((60, 165), (140, 165), w=11)
        d.arc([x + 25, y + 80, x + 85, y + 130], 0, 180, fill=c, width=W)
        d.arc([x + 115, y + 80, x + 175, y + 130], 0, 180, fill=c, width=W)
        L((55, 62), (28, 105), w=4); L((55, 62), (82, 105), w=4)
        L((145, 62), (118, 105), w=4); L((145, 62), (172, 105), w=4)
    elif name == "heart":
        d.polygon([(x + 100, y + 170), (x + 30, y + 95), (x + 30, y + 60), (x + 60, y + 35), (x + 100, y + 60), (x + 140, y + 35), (x + 170, y + 60), (x + 170, y + 95)], fill=f)
        E(28, 35, 102, 110, fill=f, w=0); E(98, 35, 172, 110, fill=f, w=0)
        L((40, 105), (75, 105), (90, 80), (110, 130), (125, 105), (160, 105), w=8)
    elif name == "medical":
        R(30, 30, 170, 170, r=24, fill=f)
        d.rectangle([x + 85, y + 55, x + 115, y + 145], fill=c)
        d.rectangle([x + 55, y + 85, x + 145, y + 115], fill=c)
    elif name == "pill":
        d.rounded_rectangle([x + 25, y + 70, x + 175, y + 130], radius=30, fill=f, outline=c, width=W)
        d.pieslice([x + 25, y + 70, x + 85, y + 130], 90, 270, fill=c)
        d.rectangle([x + 55, y + 70, x + 100, y + 130], fill=c)
    elif name == "tooth":
        d.polygon([(x + 50, y + 40), (x + 100, y + 55), (x + 150, y + 40), (x + 165, y + 80), (x + 145, y + 170), (x + 120, y + 170), (x + 100, y + 120), (x + 80, y + 170), (x + 55, y + 170), (x + 35, y + 80)], fill=f, outline=c, width=W)
    elif name == "paw":
        E(65, 95, 135, 165, fill=c, w=0)
        for cx, cy in ((48, 82), (80, 50), (120, 50), (152, 82)):
            E(cx - 18, cy - 22, cx + 18, cy + 22, fill=c, w=0)
    elif name == "bowl":
        d.chord([x + 25, y + 40, x + 175, y + 170], 0, 180, fill=f, outline=c, width=W)
        L((25, 105), (175, 105))
        for xx in (70, 100, 130):
            d.arc([x + xx - 15, y + 25, x + xx + 15, y + 85], 90, 270, fill=c, width=6)
    elif name == "house":
        d.polygon([(x + 100, y + 30), (x + 175, y + 95), (x + 25, y + 95)], fill=f, outline=c, width=W)
        R(45, 95, 155, 170, r=4, fill=f)
        R(85, 120, 115, 170, r=3, fill=c)
    elif name == "fan":
        E(30, 30, 170, 170, fill=f)
        for i in range(3):
            a = i * 2 * math.pi / 3
            d.pieslice([x + 50, y + 50, x + 150, y + 150], math.degrees(a), math.degrees(a) + 55, fill=c)
        E(88, 88, 112, 112, fill=f, w=5)
    elif name == "film":
        R(25, 70, 175, 165, r=8, fill=f)
        d.polygon([(x + 25, y + 70), (x + 165, y + 35), (x + 172, y + 60), (x + 32, y + 95)], fill=c)
        for xx in (60, 100, 140):
            L((xx, 110), (xx, 140), w=6)
    elif name == "tv":
        R(25, 45, 175, 145, r=12, fill=f)
        L((75, 170), (125, 170), w=10)
        L((100, 145), (100, 170))
        d.polygon([(x + 88, y + 75), (x + 88, y + 115), (x + 122, y + 95)], fill=c)
    elif name == "calendar":
        R(30, 45, 170, 170, r=12, fill=f)
        d.rectangle([x + 30, y + 45, x + 170, y + 80], fill=c)
        L((65, 30), (65, 60), w=10); L((135, 30), (135, 60), w=10)
        for i in range(3):
            for j in range(3):
                d.rectangle([x + 55 + i * 35, y + 95 + j * 23, x + 70 + i * 35, y + 108 + j * 23], fill=c)
    elif name == "star":
        pts = []
        for i in range(10):
            r = 75 if i % 2 == 0 else 32
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((x + 100 + r * math.cos(a), y + 105 + r * math.sin(a)))
        d.polygon(pts, fill=f, outline=c, width=W)
    elif name == "pin":
        d.pieslice([x + 45, y + 25, x + 155, y + 135], 180, 360, fill=f, outline=c, width=W)
        d.polygon([(x + 45, y + 80), (x + 155, y + 80), (x + 100, y + 175)], fill=f)
        L((45, 80), (100, 175), (155, 80))
        d.arc([x + 45, y + 25, x + 155, y + 135], 180, 360, fill=c, width=W)
        E(80, 60, 120, 100, fill=c, w=0)
    elif name == "phone":
        R(60, 20, 140, 180, r=16, fill=f)
        L((88, 40), (112, 40), w=6)
        E(92, 152, 108, 168, fill=c, w=0)
    elif name == "ruler":
        d.polygon([(x + 20, y + 140), (x + 140, y + 20), (x + 180, y + 60), (x + 60, y + 180)], fill=f, outline=c, width=W)
        for i in range(1, 8):
            px, py = 20 + i * 15, 140 - i * 15
            ln = 22 if i % 2 else 12
            L((px, py), (px + ln * 0.7, py + ln * 0.7), w=5)
    elif name == "calculator":
        R(45, 20, 155, 180, r=12, fill=f)
        d.rectangle([x + 62, y + 38, x + 138, y + 72], fill=c)
        for i in range(3):
            for j in range(3):
                d.rectangle([x + 62 + i * 28, y + 88 + j * 28, x + 80 + i * 28, y + 106 + j * 28], fill=c)
    elif name == "music":
        E(40, 120, 90, 165, fill=c, w=0)
        E(115, 105, 165, 150, fill=c, w=0)
        L((86, 140), (86, 45), (161, 30), (161, 125), w=10)
    elif name == "ball":
        E(30, 30, 170, 170, fill=f, w=10)
        d.arc([x - 30, y + 30, x + 100, y + 170], 300, 60, fill=c, width=7)
        d.arc([x + 100, y + 30, x + 230, y + 170], 120, 240, fill=c, width=7)
        L((100, 30), (100, 170), w=7)
    elif name == "globe":
        E(30, 30, 170, 170, fill=f)
        d.ellipse([x + 70, y + 30, x + 130, y + 170], outline=c, width=6)
        L((30, 100), (170, 100), w=6)
        d.arc([x + 40, y + 20, x + 160, y + 80], 20, 160, fill=c, width=5)
        d.arc([x + 40, y + 120, x + 160, y + 180], 200, 340, fill=c, width=5)
    elif name == "cards":
        d.polygon([(x + 40, y + 50), (x + 110, y + 35), (x + 130, y + 150), (x + 60, y + 165)], fill=f, outline=c, width=W)
        R(85, 40, 160, 170, r=10, fill=f)
        d.text((x + 122, y + 105), "\u2605", font=F(True, 48), fill=c, anchor="mm")
    elif name == "chat":
        R(25, 35, 175, 135, r=24, fill=f)
        d.polygon([(x + 60, y + 130), (x + 60, y + 170), (x + 100, y + 132)], fill=f, outline=c)
        for xx in (65, 100, 135):
            E(xx - 9, 76, xx + 9, 94, fill=c, w=0)
    elif name == "snowflake":
        for i in range(6):
            a = i * math.pi / 3
            ex, ey = 100 + 75 * math.cos(a), 100 + 75 * math.sin(a)
            L((100, 100), (ex, ey), w=9)
            mx, my = 100 + 48 * math.cos(a), 100 + 48 * math.sin(a)
            for s in (-0.6, 0.6):
                L((mx, my), (mx + 22 * math.cos(a + s), my + 22 * math.sin(a + s)), w=7)
    elif name == "shoe":
        d.polygon([(x + 25, y + 90), (x + 70, y + 80), (x + 100, y + 110), (x + 165, y + 125), (x + 178, y + 150), (x + 25, y + 150)], fill=f, outline=c, width=W)
        L((25, 160), (178, 160), w=10)
        L((70, 95), (82, 85), w=6); L((80, 105), (92, 95), w=6)
    elif name == "bread":
        d.chord([x + 25, y + 50, x + 175, y + 190], 180, 360, fill=f, outline=c, width=W)
        d.rectangle([x + 25, y + 118, x + 175, y + 150], fill=f, outline=c, width=W)
        for xx in (65, 100, 135):
            L((xx - 12, 90), (xx + 12, 70), w=7)
    elif name == "dish":
        R(35, 25, 165, 175, r=10, fill=f)
        L((35, 60), (165, 60), w=7)
        E(70, 85, 130, 145, w=8)
        E(50, 35, 62, 47, fill=c, w=0)
    elif name == "lang":
        R(20, 40, 115, 120, r=12, fill=f)
        R(85, 80, 180, 160, r=12, fill=f)
        d.text((x + 67, y + 80), "A", font=F(True, 48), fill=c, anchor="mm")
        d.text((x + 132, y + 120), "\u00e4", font=F(True, 48), fill=c, anchor="mm")
    elif name == "bacon":
        for k in range(2):
            pts = [(x + 25 + i * 15, y + 70 + k * 45 + (12 if i % 2 else -12)) for i in range(11)]
            d.line(pts, fill=c, width=22, joint="curve")
            d.line(pts, fill=f, width=8, joint="curve")
    else:  # generic document
        R(45, 25, 155, 175, r=10, fill=f)
        for yy in (60, 90, 120, 150):
            L((65, yy), (135, yy), w=7)


CAT_ICON = {"how-to": "house", "automotive": "car", "finance": "coin", "health": "medical",
            "lifestyle": "bowl", "culture": "star", "tools": "calculator"}


def featured(path_webp, path_og, thumb_webp, title, cat_name, color, icon):
    """Cover image: 1200x675 webp, a 1200x630 png for social cards, a 640x360 thumbnail."""
    W, H = 1200, 675
    base = rgb(color)
    dark = mix(base, (10, 15, 25), 0.35)
    im = Image.new("RGB", (W, H), dark)
    d = ImageDraw.Draw(im)
    # soft diagonal band and circles for depth
    d.polygon([(560, 0), (W, 0), (W, H), (360, H)], fill=base)
    for cx, cy, r, t in ((1050, 110, 150, 0.12), (1130, 560, 220, 0.08), (640, 640, 90, 0.10)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=mix(base, (255, 255, 255), t))
    # icon in a white disc
    cx, cy = 905, 330
    d.ellipse([cx - 175, cy - 175, cx + 175, cy + 175], fill=(255, 255, 255))
    _icon(d, icon or "doc", cx - 100, cy - 100, dark, mix(base, (255, 255, 255), 0.78))
    # text block
    d.rounded_rectangle([64, 64, 64 + d.textlength(cat_name.upper(), font=F(True, 24)) + 36, 108], radius=22, fill=(255, 255, 255))
    d.text((82, 86), cat_name.upper(), font=F(True, 24), fill=dark, anchor="lm")
    size = 62
    while True:
        font = F(True, size)
        lines = wrap(d, title, font, 560)
        if len(lines) <= 5 or size <= 40:
            break
        size -= 4
    y = 150
    for ln in lines[:6]:
        d.text((64, y), ln, font=font, fill=(255, 255, 255))
        y += int(size * 1.18)
    d.text((64, H - 70), "GeneralPedia", font=F(True, 28), fill=mix(base, (255, 255, 255), 0.75))
    im.save(path_webp, "WEBP", quality=82, method=6)
    og = im.crop((0, 22, W, 652))
    og.save(path_og, optimize=True)
    im.resize((640, 360), Image.LANCZOS).save(thumb_webp, "WEBP", quality=80, method=6)


# ------------------------------------------------------------------ in-article figures
INK = (31, 41, 55)
MUTED = (100, 110, 125)
LINE = (226, 230, 236)


def _canvas(h, title, color):
    W = 1200
    im = Image.new("RGB", (W, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W - 1, h - 1], outline=LINE, width=2)
    d.rectangle([0, 0, W, 10], fill=color)
    d.text((48, 52), title, font=F(True, 38), fill=INK)
    return im, d


def figure(path, kind, title, data, color_hex):
    color = rgb(color_hex)
    soft = mix(color, (255, 255, 255), 0.88)
    W = 1200
    if kind == "steps":
        items = [s.strip() for s in data.split(";") if s.strip()]
        rows = []
        tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        for s in items:
            rows.append(wrap(tmp, s, F(False, 30), W - 260))
        h = 130 + sum(max(1, len(r)) * 42 + 44 for r in rows) + 20
        im, d = _canvas(h, title, color)
        y = 125
        for i, r in enumerate(rows, 1):
            bh = max(1, len(r)) * 42 + 24
            d.rounded_rectangle([48, y, W - 48, y + bh], radius=14, fill=soft)
            d.ellipse([70, y + bh / 2 - 28, 126, y + bh / 2 + 28], fill=color)
            d.text((98, y + bh / 2), str(i), font=F(True, 30), fill=(255, 255, 255), anchor="mm")
            ty = y + 12
            for ln in r:
                d.text((156, ty), ln, font=F(False, 30), fill=INK)
                ty += 42
            y += bh + 20
    elif kind in ("facts", "timeline"):
        pairs = [p.split("=", 1) for p in data.split(";") if "=" in p]
        tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        lw = 300 if kind == "facts" else 200
        rows = [(k.strip(), wrap(tmp, v.strip(), F(False, 30), W - 150 - lw)) for k, v in pairs]
        h = 130 + sum(len(v) * 40 + 36 for _, v in rows) + 20
        im, d = _canvas(h, title, color)
        y = 125
        for i, (k, v) in enumerate(rows):
            rh = len(v) * 40 + 36
            if kind == "facts":
                if i % 2 == 0:
                    d.rectangle([48, y, W - 48, y + rh], fill=soft)
                d.text((72, y + 18), k, font=F(True, 30), fill=mix(color, INK, 0.35))
            else:
                d.line([(lw + 20, y), (lw + 20, y + rh)], fill=color, width=6)
                d.ellipse([lw + 6, y + 16, lw + 34, y + 44], fill=color)
                d.text((72, y + 14), k, font=F(True, 32), fill=mix(color, INK, 0.35))
            ty = y + 18
            for ln in v:
                d.text((lw + 70, ty), ln, font=F(False, 30), fill=INK)
                ty += 40
            y += rh
    elif kind == "bars":
        spec, unit = (data.split("|") + [""])[:2]
        pairs = [(k.strip(), float(v)) for k, v in (p.split("=", 1) for p in spec.split(";") if "=" in p)]
        h = 140 + len(pairs) * 78 + 30
        im, d = _canvas(h, title, color)
        mx = max(v for _, v in pairs) or 1
        lsize = 28
        while lsize > 20 and max(d.textlength(k, font=F(False, lsize)) for k, _ in pairs) > 440:
            lsize -= 2
        lw = int(min(max(d.textlength(k, font=F(False, lsize)) for k, _ in pairs), 440)) + 80
        y = 130
        for k, v in pairs:
            d.text((48, y + 22), k, font=F(False, lsize), fill=INK, anchor="lm")
            bw = int((W - lw - 230) * v / mx)
            d.rounded_rectangle([lw, y, lw + max(bw, 8), y + 46], radius=8, fill=color)
            label = (f"{v:,.2f}".rstrip("0").rstrip(".") if v % 1 else f"{int(v):,}") + (" " + unit.strip() if unit.strip() else "")
            d.text((lw + max(bw, 8) + 16, y + 23), label, font=F(True, 28), fill=INK, anchor="lm")
            y += 78
    elif kind == "compare":
        cols = [p.split("=", 1) for p in data.split(";") if "=" in p][:2]
        tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        colw = (W - 48 * 2 - 30) // 2
        lists = [[wrap(tmp, it.strip(), F(False, 28), colw - 80) for it in v.split(",") if it.strip()] for _, v in cols]
        hh = max(sum(len(x) * 38 + 18 for x in l) for l in lists)
        h = 130 + 70 + hh + 50
        im, d = _canvas(h, title, color)
        for ci, (head, _) in enumerate(cols):
            x0 = 48 + ci * (colw + 30)
            fill = color if ci == 0 else mix(color, INK, 0.45)
            d.rounded_rectangle([x0, 120, x0 + colw, h - 30], radius=14, fill=soft if ci == 0 else (243, 244, 246))
            d.rounded_rectangle([x0, 120, x0 + colw, 182], radius=14, fill=fill)
            d.text((x0 + colw / 2, 151), head.strip(), font=F(True, 30), fill=(255, 255, 255), anchor="mm")
            y = 205
            for it in lists[ci]:
                d.ellipse([x0 + 28, y + 12, x0 + 44, y + 28], fill=fill)
                for ln in it:
                    d.text((x0 + 60, y), ln, font=F(False, 28), fill=INK)
                    y += 38
                y += 18
    elif kind == "checklist":
        items = [s.strip() for s in data.split(";") if s.strip()]
        tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        rows = [wrap(tmp, s, F(False, 30), W - 220) for s in items]
        h = 130 + sum(len(r) * 42 + 22 for r in rows) + 30
        im, d = _canvas(h, title, color)
        y = 128
        for r in rows:
            d.rounded_rectangle([56, y + 4, 92, y + 40], radius=8, outline=color, width=4)
            d.line([(64, y + 22), (72, y + 31), (86, y + 12)], fill=color, width=5)
            for ln in r:
                d.text((120, y), ln, font=F(False, 30), fill=INK)
                y += 42
            y += 22
    else:
        raise ValueError(kind)
    im.save(path, "WEBP", quality=85, method=6)
    return im.size
