#!/usr/bin/env python3
"""KARA Duo luxury floor display unit, 112 x 49 x 248 cm.

Generates fully vector shop drawings (SVG with embedded fonts + one PDF) from
the geometry below. All model units are centimetres; the sheet units are mm.

    python3 display-stand/src/build.py
"""
import base64, math, os, subprocess, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "out")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- brand
IVORY = "#FAF7F8"; LAV = "#D0B9D9"; MAUVE = "#654A70"; PINK = "#DD4E94"
LAV_L = "#E7DAEC"; LAV_XL = "#F3ECF6"; LAV_D = "#A98BB5"; PINK_L = "#E98ABC"
GOLD = "#C9A876"; GOLD_D = "#9E7F52"; GOLD_L = "#E8D3AE"; INK = "#2B2230"
LINE = "#2B2230"

# ---------------------------------------------------------------- geometry (cm)
W, H, D = 112.0, 248.0, 49.0
SIDE = 4.0                      # side panels: 2 x 18 mm MDF + 4 mm veneer
IW = W - 2 * SIDE               # 104 internal
PLINTH = 10.0                   # recessed kick
DRAWER_TOP = PLINTH             # display starts on the plinth (as in the KARA Duo design)
PITCH = 33.5                    # 6 tiers x 33.5 = 201 (KARA Duo design)
NT = 6
TIER_Z = [DRAWER_TOP + PITCH * i for i in range(NT)]   # 10 .. 177.5
TOP_Z = DRAWER_TOP + PITCH * NT                          # 211 -> header 37
CAP = 2.0                                                # top cap 246-248
BT = 1.8                                                 # board thickness
# tier section (y = depth from front face)
PROF_Y = 2.5; PROF_DN = 2.7; PROF_UP = 2.3              # front alu profile 50 mm
TRAY_Y0, TRAY_Y1, TRAY_ANG, TRAY_T = 2.5, 20.0, 20.0, 1.2
TRAY_RISE = (TRAY_Y1 - TRAY_Y0) * math.tan(math.radians(TRAY_ANG))  # 5.1
LIP_Y0, LIP_Y1 = 20.0, 20.6
DECKA_Y0, DECKA_Y1 = 20.6, 32.0
DECKB_Y0, DECKB_Y1, DECKB_H = 32.0, 44.2, 5.0
BAND = 2.2                      # printed name band at tray front
LBOX_Y0, LBOX_Y1 = 44.2, 47.2                           # back light box
BACK_Y0 = 47.2
HEADER_BOX = 12.0
PROF_FILL = "url(#gGold)"      # front profile / bezel finish in section & plan
PREFIX = "KARA-Duo_display"
ROW_H = 6.2
NSHEETS = 2
PROJECT_EN = "KARA Duo — Luxury Floor Display Unit  112 × 49 × 248 cm"
SHEETS = None                  # optional callable -> [(name, svg), ...]
OPTION = ""
PLAN_TIER, PLAN_TITLE, PLAN_TITLE_AR = 5, "PLAN AT TIER T6 (EYESHADOW)", "مسقط أفقي — رف الباليتات"
TRAY_TIERS = (2, 3)

# ---------------------------------------------------------------- planogram
# Row order, bay widths and product sizes measured from the KARA Duo design
# (render scaled to its 112 x 248 cm stand). pw x ph = product width x height cm.
# (en, ar, bay_w, tester_kind, testers, pw, ph, pack_colour, tester_colour)
P = lambda *a: dict(zip(("en", "ar", "w", "kind", "nt", "pw", "ph", "col", "tcol"), a))
TIERS = [
    ("T1", "المجموعات والجسم · Sets & Body", [
        P("Body Glow Collection", "مجموعة بودي جلو", 25.5, "kit", 1, 24.0, 22.0, "#A22D6E", "#C93E82"),
        P("Star Dream", "ستار دريم", 13, "squeeze", 1, 7.0, 21.5, "#E2AE72", "#D9A066"),
        P("Cosmic Shine", "كوزميك شاين", 12, "squeeze", 1, 7.0, 21.5, "#E9A1A0", "#E58FAE"),
        P("Body Glow Brush", "فرشاة بودي جلو", 17, "brush", 1, 13.0, 16.5, "#F6B8D0", PINK_L),
        P("Setting Spray", "بخاخ تثبيت", 13.5, "spray", 1, 5.2, 26.0, IVORY, "#F2EEF2"),
        P("Body Mist", "معطر الجسم", 23, "mist", 2, 8.5, 19.0, "#F3D9C8", "#E9B9A0"),
    ]),
    ("T2", "الأساس والإضاءة · Base & Glow", [
        P("Primer", "برايمر", 17.5, "squeeze", 2, 6.0, 20.0, IVORY, "#F1E6DA"),
        P("Foundation Stick", "ستيك", 17.5, "stick", 3, 4.2, 17.0, IVORY, "#8A5A3C"),
        P("Heart Gloss", "ملمع القلب", 17.5, "wand", 3, 4.5, 23.0, "#F7C6D6", "#D79A6A"),
        P("Loose Powder", "بودرة سائبة", 25.5, "jar", 2, 11.0, 9.5, "#F2C9B8", "#E9B9A4"),
        P("Highlighter", "هايلايتر", 26, "compact", 2, 10.5, 10.5, "#EFE9E6", "#EAD9C6"),
    ]),
    ("T3", "الشفاه والخدود · Lips & Cheek", [
        P("Lip Gloss Red", "ملمع أحمر", 21.5, "wand", 3, 5.0, 16.5, "#C8323A", "#B8282F"),
        P("Perfect Blur", "بيرفكت بلر", 22, "compact", 1, 14.0, 14.0, "#F4C9CF", "#F2C2C8"),
        P("Heart Blush", "بلاشر القلب", 31, "heart", 2, 11.5, 11.0, "#E8736F", "#E4655F"),
        P("HALO Highlighter", "هايلايتر هالو", 29.5, "square", 2, 11.3, 12.7, "#EDEBF0", "#D9A36F"),
    ]),
    ("T4", "الشفاه · Lips", [
        P("Vibe Out", "قلوسي فايب أوت", 21, "wand", 2, 5.5, 17.5, "#C98663", "#B9775E"),
        P("Glossy Lip", "قلوسي", 21, "wand", 2, 5.2, 16.5, "#D8423F", "#E05A3A"),
        P("Clear Gloss", "ملمع شفاف", 21, "wand", 2, 5.2, 18.5, "#F3B6C9", "#E6E1EA"),
        P("Rod Rouge", "رود روج", 21, "wand", 2, 5.6, 16.0, "#F1A9C0", "#7E1F2C"),
        P("Holo Gloss", "ملمع هولو", 20, "wand", 3, 4.3, 19.0, LAV_XL, "#E6E9F2"),
    ]),
    ("T5", "الوجه والعيون · Face & Eyes", [
        P("Face Focus", "فيس فوكس", 21, "palette", 1, 17.5, 15.5, "#6B4A3C", "#6B4A3C"),
        P("Contour Palette", "باليت كونتور", 21, "palette", 1, 18.5, 15.0, "#5A3E33", "#5A3E33"),
        P("Face Palette", "باليت وجه", 20, "palette", 1, 17.5, 15.5, "#2E2A2E", "#2E2A2E"),
        P("Mascara", "ماسكارا", 15, "wand", 2, 2.4, 17.0, "#C9C6CC", "#B9B4BC"),
        P("Eyeliner", "آيلاينر", 13, "pencil", 3, 1.2, 18.0, "#D6D3D8", "#2E2A2E"),
        P("Brow Pencil", "قلم حواجب", 14, "pencil", 3, 1.5, 21.0, IVORY, "#3A2A25"),
    ]),
    ("T6", "باليتات الظلال · Eyeshadow", [
        P("Eyeshadow Palette 01", "باليت ظلال ٠١", 26, "palette", 1, 22.0, 14.0, "#2E2A2E", "#2E2A2E"),
        P("Eyeshadow Palette 02", "باليت ظلال ٠٢", 26, "palette", 1, 22.0, 14.0, "#F2D33A", "#F2D33A"),
        P("Eyeshadow Palette 03", "باليت ظلال ٠٣", 26, "palette", 1, 22.0, 14.0, "#D9473A", "#D9473A"),
        P("Oh Darling", "أوه دارلنق", 26, "palette", 1, 22.0, 14.0, "#F5EBDD", "#F5EBDD"),
    ]),
]


def box_dims(b):
    """Retail carton W x H x D (cm) = product + 5 mm."""
    d = {"palette": 2.0, "squeeze": 3.5, "compact": 3.0, "square": 3.0, "heart": 2.5, "kit": 5.0, "brush": 6.0}
    pd = d.get(b["kind"], b["pw"])
    if b["kind"] == "jar":
        pd = b["pw"]
    return b["pw"] + 0.5, b["ph"] + 0.5, pd + 0.5


def cup_spec(b):
    """('round'|'rect'|'heart', dims..., 'THRU'|'POCKET') for the CNC tray."""
    k, pw, ph = b["kind"], b["pw"], b["ph"]
    if k == "tile":
        return ("rect", pw + 0.4, 0.8, "SLOT")
    if k == "palette":
        return ("rect", pw + 0.4, ph + 0.4, "POCKET")
    if k == "square":
        return ("rect", pw + 0.4, ph * 0.0 + pw + 0.4, "POCKET")
    if k == "kit":
        return ("rect", pw + 0.4, 5.4, "POCKET")
    if k == "heart":
        return ("heart", pw + 0.4, "POCKET")
    if k in ("compact", "jar"):
        return ("round", pw + 0.4, "POCKET")
    if k == "squeeze":
        return ("round", round(pw * 0.6, 1) + 0.4, "THRU")
    if k == "brush":
        return ("round", 5.4, "THRU")
    return ("round", pw + 0.4, "THRU")


def cup_w(b):
    c = cup_spec(b)
    return c[1]


def prepare(tiers):
  for t in tiers:
    assert abs(sum(b["w"] for b in t[2]) - IW) < 1e-6, (t[0], sum(b["w"] for b in t[2]))
    for b_ in t[2]:
        b_["bw"], b_["bh"], b_["bd"] = box_dims(b_)
        # testers spaced evenly, at least 10 mm between cups
        b_["n"] = 0 if b_["kind"] == "tile" else max(1, min(b_["nt"], int(b_["w"] // (cup_w(b_) + 1.0))))


prepare(TIERS)
for t in TIERS:
    assert abs(sum(b["w"] for b in t[2]) - IW) < 1e-6, (t[0], sum(b["w"] for b in t[2]))

# ---------------------------------------------------------------- svg helpers
def f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


class Svg:
    def __init__(s):
        s.e = []

    def add(s, x):
        s.e.append(x)

    def rect(s, x, y, w, h, fill="none", stroke=None, sw=0.18, rx=0, extra=""):
        if w < 0: x, w = x + w, -w
        if h < 0: y, h = y + h, -h
        st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
        r = f' rx="{f(rx)}"' if rx else ""
        s.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"{st}{r} {extra}/>')

    def line(s, x1, y1, x2, y2, stroke=LINE, sw=0.18, dash=None, extra=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{stroke}" stroke-width="{f(sw)}"{d} {extra}/>')

    def poly(s, pts, fill="none", stroke=None, sw=0.18, close=True, extra=""):
        p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
        st = f' stroke="{stroke}" stroke-width="{f(sw)}" stroke-linejoin="round"' if stroke else ""
        tag = "polygon" if close else "polyline"
        s.add(f'<{tag} points="{p}" fill="{fill}"{st} {extra}/>')

    def path(s, d, fill="none", stroke=None, sw=0.18, extra=""):
        st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
        s.add(f'<path d="{d}" fill="{fill}"{st} {extra}/>')

    def circle(s, cx, cy, r, fill="none", stroke=None, sw=0.18, extra=""):
        st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
        s.add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"{st} {extra}/>')

    def ellipse(s, cx, cy, rx, ry, fill="none", stroke=None, sw=0.18, extra=""):
        st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
        s.add(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{st} {extra}/>')

    def text(s, x, y, t, size=2.5, fill=INK, anchor="start", font="mont", weight=500, extra="", ls=0):
        fam = {"mont": "Montserrat, Cairo, sans-serif", "cairo": "Cairo, sans-serif",
               "allura": "Allura, cursive"}[font]
        l = f' letter-spacing="{f(ls)}"' if ls else ""
        t = t.replace("&", "&amp;")
        s.add(f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-size="{f(size)}" font-weight="{weight}" '
              f'fill="{fill}" text-anchor="{anchor}"{l} {extra}>{t}</text>')

    def ar(s, x, y, t, size=2.5, fill=INK, side="right", weight=600, extra=""):
        """Arabic text. side = which edge x refers to (right / left / middle)."""
        anchor = {"right": "start", "left": "end", "middle": "middle"}[side]
        s.add(f'<text x="{f(x)}" y="{f(y)}" font-family="Cairo, sans-serif" font-size="{f(size)}" '
              f'font-weight="{weight}" fill="{fill}" direction="rtl" unicode-bidi="embed" '
              f'text-anchor="{anchor}" {extra}>{t}</text>')

    def g(s, open_=True, extra=""):
        s.add(f"<g {extra}>" if open_ else "</g>")


# ---------------------------------------------------------------- dimensions
DIM = "#3D3346"


def tick(sv, x, y):
    sv.line(x - 0.9, y + 0.9, x + 0.9, y - 0.9, DIM, 0.35)


def dim_h(sv, x1, x2, y, ref_y=None, txt=None, size=2.6, gap=1.2, ext=1.5, above=True):
    """Horizontal dimension at paper height y; extension lines from ref_y."""
    if ref_y is not None:
        sgn = 1 if ref_y > y else -1
        for x in (x1, x2):
            sv.line(x, ref_y - sgn * gap, x, y - sgn * ext, DIM, 0.13)
    sv.line(x1 - 1.5, y, x2 + 1.5, y, DIM, 0.18)
    tick(sv, x1, y); tick(sv, x2, y)
    if txt is not None:
        sv.text((x1 + x2) / 2, y - 0.9 if above else y + size + 0.4, txt, size, DIM, "middle", weight=600)


def dim_v(sv, y1, y2, x, ref_x=None, txt=None, size=2.6, gap=1.2, ext=1.5, left=True):
    if ref_x is not None:
        sgn = 1 if ref_x > x else -1
        for y in (y1, y2):
            sv.line(ref_x - sgn * gap, y, x - sgn * ext, y, DIM, 0.13)
    sv.line(x, y1 - 1.5 if y1 < y2 else y1 + 1.5, x, y2 + 1.5 if y1 < y2 else y2 - 1.5, DIM, 0.18)
    tick(sv, x, y1); tick(sv, x, y2)
    if txt is not None:
        cy = (y1 + y2) / 2
        tx = x - 0.9 if left else x + 0.9 + size
        sv.add(f'<text x="{f(tx)}" y="{f(cy)}" font-family="Montserrat, sans-serif" font-size="{f(size)}" '
               f'font-weight="600" fill="{DIM}" text-anchor="middle" transform="rotate(-90 {f(tx)} {f(cy)})">{txt}</text>')


def fmt(v):
    return f(round(v, 1))


def bubble(sv, x, y, n, r=2.2, fill=MAUVE):
    sv.circle(x, y, r, fill, None)
    sv.text(x, y + 1.0, str(n), 2.6, "#fff", "middle", weight=700)


def leader(sv, x1, y1, x2, y2, n):
    sv.line(x1, y1, x2, y2, MAUVE, 0.2)
    sv.circle(x1, y1, 0.45, MAUVE)
    bubble(sv, x2, y2, n)


# ---------------------------------------------------------------- shared defs
def defs():
    k = []
    k.append(f'''
<linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{GOLD_L}"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD_D}"/></linearGradient>
<linearGradient id="gGoldV" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{GOLD_D}"/><stop offset=".5" stop-color="{GOLD_L}"/><stop offset="1" stop-color="{GOLD_D}"/></linearGradient>
<linearGradient id="gMauve" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#523b5c"/><stop offset=".5" stop-color="{MAUVE}"/><stop offset="1" stop-color="#523b5c"/></linearGradient>
<linearGradient id="gMauveV" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#735683"/><stop offset="1" stop-color="#58405f"/></linearGradient>
<radialGradient id="gBack" cx=".5" cy=".45" r=".75">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="{LAV_XL}"/><stop offset="1" stop-color="{LAV_L}"/></radialGradient>
<linearGradient id="gWash" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FFF8EC" stop-opacity=".85"/><stop offset="1" stop-color="#FFF8EC" stop-opacity="0"/></linearGradient>
<radialGradient id="gArch" cx=".5" cy=".55" r=".7">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="{LAV_XL}"/><stop offset="1" stop-color="{LAV}"/></radialGradient>
<linearGradient id="gTray" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EFE8EA"/></linearGradient>
<linearGradient id="gGlass" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#ffffff" stop-opacity=".0"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
<pattern id="hMDF" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <line x1="0" y1="0" x2="0" y2="1.6" stroke="{LINE}" stroke-width=".12"/></pattern>
<pattern id="hAcr" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
  <line x1="0" y1="0" x2="0" y2="2.4" stroke="{LAV_D}" stroke-width=".12"/></pattern>
<pattern id="hSolid" width="1.2" height="1.2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <line x1="0" y1="0" x2="0" y2="1.2" stroke="{LINE}" stroke-width=".1"/><line x1=".6" y1="0" x2=".6" y2="1.2" stroke="{LINE}" stroke-width=".05"/></pattern>
<g id="kh"><g opacity=".9">
  <ellipse cx="0" cy="-1.25" rx=".62" ry="1.15" fill="{LAV}"/><ellipse cx="0" cy="1.25" rx=".62" ry="1.15" fill="{LAV}"/>
  <ellipse cx="-1.25" cy="0" rx="1.15" ry=".62" fill="{LAV}"/><ellipse cx="1.25" cy="0" rx="1.15" ry=".62" fill="{LAV}"/>
  <circle r=".42" fill="{PINK_L}"/></g></g>
<g id="spark"><path d="M0,-1.6 C.2,-.3 .3,-.2 1.6,0 C.3,.2 .2,.3 0,1.6 C-.2,.3 -.3,.2 -1.6,0 C-.3,-.2 -.2,-.3 0,-1.6Z" fill="{PINK}"/></g>
''')
    return "<defs>" + "".join(k) + "</defs>"


def font_css():
    d = os.path.join(ROOT, "fonts")
    b = lambda n: base64.b64encode(open(os.path.join(d, n), "rb").read()).decode()
    ar_range = "U+0600-06FF, U+0750-077F, U+08A0-08FF, U+FB50-FDFF, U+FE70-FEFF, U+200C-200F"
    return f"""
@font-face{{font-family:Montserrat;font-weight:100 900;src:url(data:font/woff2;base64,{b('montserrat-latin.woff2')}) format('woff2');}}
@font-face{{font-family:Allura;src:url(data:font/woff2;base64,{b('allura-latin.woff2')}) format('woff2');}}
@font-face{{font-family:Cairo;font-weight:200 1000;src:url(data:font/woff2;base64,{b('cairo-arabic.woff2')}) format('woff2');unicode-range:{ar_range};}}
@font-face{{font-family:Cairo;font-weight:200 1000;src:url(data:font/woff2;base64,{b('cairo-latin.woff2')}) format('woff2');unicode-range:U+0000-00FF, U+0131, U+0152-0153, U+02C6, U+2000-206F, U+2122, U+2212;}}
"""


# ---------------------------------------------------------------- logo
def logo(sv, cx, cy, h, color=IVORY):
    """KARA Duo wordmark approximation (replace with the official vector logo)."""
    sv.text(cx - h * 0.95, cy, "KARA", h * 0.62, color, "middle", "mont", 500, ls=h * 0.16)
    sv.text(cx + h * 1.05, cy + h * 0.12, "Duo", h * 1.45, color, "middle", "allura", 400)


# ---------------------------------------------------------------- product drawings (front view)
def draw_box(sv, x, ybase, w, h, col, k, label=True):
    """Upright retail box, front face, at paper coords; ybase = bottom edge."""
    dark = MAUVE if col in (IVORY, LAV_L, LAV_XL, "#F5EBDD", "#F6C7DA", "#F7C6D6", "#F4C9CF", "#F3B6C9") else IVORY
    sv.rect(x, ybase - h, w, h, col, "#00000033", 0.08)
    sv.rect(x, ybase - h, w * 0.18, h, "#FFFFFF22")
    if label and w > 2.4 and h > 2.4:
        if w >= h * 0.6 and w > 6:
            sv.text(x + w / 2, ybase - h * 0.5 + 0.35, "KARA", min(h * 0.12, 1.1), dark, "middle", ls=0.15)
            sv.text(x + w / 2, ybase - h * 0.5 + 1.7, "Duo", min(h * 0.22, 2.2), dark, "middle", "allura")
        else:
            sv.add(f'<text x="{f(x + w / 2 + 0.35)}" y="{f(ybase - h / 2)}" font-family="Montserrat" font-size="{f(min(w * 0.42, 1.0))}" '
                   f'fill="{dark}" text-anchor="middle" letter-spacing=".12" transform="rotate(-90 {f(x + w / 2 + 0.35)} {f(ybase - h / 2)})">KARA Duo</text>')


def draw_tester(sv, bay, cx, ybase, k):
    """Tester standing in its tray cup at real (design) size; cx/ybase paper coords."""
    kind, col, tcol = bay["kind"], bay["col"], bay["tcol"]
    pw, ph = bay["pw"] * k, bay["ph"] * k
    sh = "#00000040"
    if kind in ("wand", "pencil", "stick"):
        ybase += 1.2 * k                       # seated 12 mm in cup sleeve
        capf = {"wand": 0.33, "pencil": 0.22, "stick": 0.3}[kind]
        sv.rect(cx - pw / 2, ybase - ph * (1 - capf), pw, ph * (1 - capf), tcol if kind != "pencil" else col, sh, 0.08, rx=pw * 0.18)
        sv.rect(cx - pw / 2, ybase - ph, pw, ph * capf, col if kind != "pencil" else IVORY, sh, 0.08, rx=pw * 0.25)
        if kind == "pencil":
            sv.poly([(cx - pw / 2, ybase - ph), (cx + pw / 2, ybase - ph), (cx, ybase - ph - 1.2 * k)], tcol)
        sv.rect(cx - pw / 2 + pw * 0.14, ybase - ph + 0.3, pw * 0.16, ph - 0.6, "#FFFFFF55")
        if pw > 3.5 * k * 0.9 and kind == "wand":
            sv.add(f'<text x="{f(cx + 0.4)}" y="{f(ybase - ph * 0.35)}" font-family="Montserrat" font-size="{f(min(pw * 0.32, 1.6))}" font-weight="700" '
                   f'fill="#FFFFFFCC" text-anchor="middle" transform="rotate(-90 {f(cx + 0.4)} {f(ybase - ph * 0.35)})">{bay["en"].split()[0].upper()}</text>')
    elif kind == "squeeze":
        ybase += 1.2 * k
        sv.path(f"M{f(cx - pw / 2)},{f(ybase - ph * 0.16)} L{f(cx - pw / 2 + 0.2 * k)},{f(ybase - ph)} "
                f"L{f(cx + pw / 2 - 0.2 * k)},{f(ybase - ph)} L{f(cx + pw / 2)},{f(ybase - ph * 0.16)} Z", col, sh, 0.08)
        sv.rect(cx - pw * 0.3, ybase - ph * 0.16, pw * 0.6, ph * 0.16, "#FFFFFF", sh, 0.08)
        sv.rect(cx - pw / 2 + pw * 0.12, ybase - ph + 0.4, pw * 0.14, ph * 0.75, "#FFFFFF44")
        sv.add(f'<text x="{f(cx + 0.4)}" y="{f(ybase - ph * 0.58)}" font-family="Allura" font-size="{f(pw * 0.45)}" '
               f'fill="{MAUVE}" text-anchor="middle" transform="rotate(-90 {f(cx + 0.4)} {f(ybase - ph * 0.58)})">Duo</text>')
    elif kind in ("compact", "jar", "square"):
        ht = (2.6 if kind != "jar" else bay["ph"] * 0.75) * k
        if kind == "jar":
            sv.rect(cx - pw / 2, ybase - ht, pw, ht * 0.55, "#E8B9A6", sh, 0.08, rx=0.5)
            sv.rect(cx - pw / 2, ybase - ht * 0.45, pw, ht * 0.45, "#F3E3DC", sh, 0.08, rx=0.5)
        else:
            sv.rect(cx - pw / 2, ybase - ht, pw, ht, col if kind == "square" else "#F4EFEE", sh, 0.08, rx=ht * 0.25 if kind != "square" else 0.3)
            sv.ellipse(cx, ybase - ht * 0.6, pw * 0.36, ht * 0.27, tcol)
    elif kind == "heart":
        ht = bay["ph"] * 0.55 * k
        x0, y0 = cx, ybase - ht
        sv.path(f"M{f(x0)},{f(ybase)} C{f(x0 - pw * .55)},{f(ybase - ht * .45)} {f(x0 - pw * .45)},{f(y0 - ht * .3)} {f(x0)},{f(y0 + ht * .15)} "
                f"C{f(x0 + pw * .45)},{f(y0 - ht * .3)} {f(x0 + pw * .55)},{f(ybase - ht * .45)} {f(x0)},{f(ybase)}Z", col, sh, 0.08)
    elif kind == "palette":
        ht = 2.0 * k
        lid = bay["ph"] * 0.55 * k                 # open lid leaning on back stop (foreshortened)
        sv.rect(cx - pw / 2, ybase - ht - lid, pw, lid, col, "#00000055", 0.08)
        if col not in ("#F5EBDD",):
            sv.text(cx, ybase - ht - lid * 0.45, "KARA", min(lid * 0.16, 1.4 * k * 0.5), IVORY, "middle", ls=0.2)
        sv.rect(cx - pw / 2, ybase - ht, pw, ht, col, "#00000055", 0.08)
        n = 6
        for i in range(n):
            px = cx - pw / 2 + pw * (i + 0.6) / (n + 0.2)
            hue = ["#E9C2B5", "#C98B76", "#8E5A4A", "#DDA3B8", "#B2766F", "#6E4B45"][i]
            sv.rect(px - pw / (n * 2.8), ybase - ht * 0.8, pw / (n * 1.4), ht * 0.45, hue)
    elif kind == "brush":
        sv.rect(cx - pw * 0.32, ybase - ph * 0.42, pw * 0.64, ph * 0.42, col, sh, 0.08)
        sv.text(cx, ybase - ph * 0.2, "Body Glow", pw * 0.16, MAUVE, "middle", "allura")
        sv.path(f"M{f(cx - pw / 2)},{f(ybase - ph * 0.42)} Q{f(cx - pw * 0.25)},{f(ybase - ph * 1.05)} {f(cx)},{f(ybase - ph * 0.88)} "
                f"Q{f(cx + pw * 0.25)},{f(ybase - ph * 1.05)} {f(cx + pw / 2)},{f(ybase - ph * 0.42)} Z", tcol, "#00000030", 0.08)
    elif kind == "kit":
        wd, ht = pw * 0.92, bay["ph"] * 0.5 * k
        sv.rect(cx - wd / 2, ybase - ht, wd, ht, col, "#00000055", 0.08)
        sv.text(cx, ybase - ht * 0.6, "Body Glow", wd * 0.09, "#F2C14E", "middle", "allura")
        sv.rect(cx - wd * 0.42, ybase - ht * 0.42, wd * 0.16, ht * 0.34, IVORY)
        sv.rect(cx + wd * 0.26, ybase - ht * 0.42, wd * 0.16, ht * 0.34, IVORY)
        sv.rect(cx - wd * 0.1, ybase - ht * 0.42, wd * 0.2, ht * 0.34, PINK_L)
    elif kind == "spray":
        ybase += 1.2 * k
        sv.rect(cx - pw / 2, ybase - ph * 0.82, pw, ph * 0.82, tcol, sh, 0.08, rx=pw * 0.15)
        sv.rect(cx - pw * 0.3, ybase - ph, pw * 0.6, ph * 0.18, "#FFFFFF", sh, 0.08)
        sv.rect(cx - pw / 2 + pw * 0.14, ybase - ph * 0.78, pw * 0.15, ph * 0.7, "#FFFFFF88")
        sv.add(f'<text x="{f(cx + 0.4)}" y="{f(ybase - ph * 0.4)}" font-family="Allura" font-size="{f(pw * 0.55)}" '
               f'fill="{MAUVE}" text-anchor="middle" transform="rotate(-90 {f(cx + 0.4)} {f(ybase - ph * 0.4)})">Duo</text>')
    elif kind == "mist":
        sv.path(f"M{f(cx)},{f(ybase - ph * 0.62)} L{f(cx + pw / 2)},{f(ybase - ph * 0.36)} L{f(cx + pw * 0.4)},{f(ybase - ph * 0.04)} "
                f"L{f(cx - pw * 0.4)},{f(ybase - ph * 0.04)} L{f(cx - pw / 2)},{f(ybase - ph * 0.36)} Z", tcol, sh, 0.08)
        sv.rect(cx - pw * 0.1, ybase - ph * 0.72, pw * 0.2, ph * 0.1, GOLD)
        sv.ellipse(cx - pw * 0.18, ybase - ph * 0.88, pw * 0.26, ph * 0.13, "#E9DCCB")


def tester_slots(bay, x0, k):
    """Return tester centre x positions (paper) inside bay width."""
    w = bay["w"] * k
    n = bay["n"]
    return [x0 + w * (i + 0.5) / n for i in range(n)]


def draw_tier_front(sv, ox, oy, k, z0, tier, detail=False):
    """Front elevation of one tier between z0 and z0+PITCH. ox = paper x of internal left edge."""
    Z = lambda z: oy - z * k
    # light wash from LED under next board
    sv.rect(ox, Z(z0 + PITCH - PROF_DN), IW * k, 9 * k, "url(#gWash)")
    x = ox
    for bay in tier[2]:
        bw = bay["w"] * k
        # stock deck B (rear, raised)
        n = max(1, int((bay["w"] - 1.5) // (bay["bw"] + 0.4)))
        tot = n * bay["bw"] + (n - 1) * 0.4
        sx = x + (bw - tot * k) / 2
        for i in range(n):
            draw_box(sv, sx + i * (bay["bw"] + 0.4) * k, Z(z0 + BT + DECKB_H), bay["bw"] * k, min(bay["bh"], PITCH - 2 * BT - DECKB_H) * k, bay["col"], k)
        # deck A (front stock) - shifted half pitch so rear row reads
        n2 = max(1, int((bay["w"] - 1.5) // (bay["bw"] + 0.8)))
        tot2 = n2 * bay["bw"] + (n2 - 1) * 0.8
        sx2 = x + (bw - tot2 * k) / 2
        for i in range(n2):
            draw_box(sv, sx2 + i * (bay["bw"] + 0.8) * k, Z(z0 + BT), bay["bw"] * k, bay["bh"] * k, bay["col"], k)
        # acrylic divider
        if x > ox:
            sv.rect(x - 0.15 * k, Z(z0 + BT + 8), 0.3 * k, 8 * k, "#FFFFFF66", "#9C8AA8", 0.1)
        x += bw
    # tester tray (projected): ivory corian band
    ty0, ty1 = Z(z0 + PROF_UP), Z(z0 + PROF_UP + TRAY_RISE + TRAY_T)
    sv.rect(ox, ty1, IW * k, ty0 - ty1, "url(#gTray)", "#00000030", 0.1)
    x = ox
    for bay in tier[2]:
        for cx in tester_slots(bay, x, k):
            # rose-gold cup ring
            if bay["kind"] not in ("palette", "kit", "compact", "square", "heart", "jar"):
                    sv.ellipse(cx, Z(z0 + PROF_UP + TRAY_RISE * 0.62), (cup_w(bay) / 2 + 0.5) * k, 0.55 * k, GOLD, None)
            draw_tester(sv, bay, cx, Z(z0 + PROF_UP + TRAY_RISE * 0.62), k)
        # printed names on tray lip
        cx = x + bay["w"] * k / 2
        sz = 0.95 * k if not detail else 1.05 * k
        sv.text(cx, Z(z0 + PROF_UP + 0.95), bay["en"].upper(), sz * 0.55, MAUVE, "middle", weight=600, ls=0.12 * k)
        sv.ar(cx, Z(z0 + PROF_UP + 0.05), bay["ar"], sz * 0.6, MAUVE, "middle", 600)
        x += bay["w"] * k
    # front champagne profile with price strip
    sv.rect(ox - 0.1, Z(z0 + PROF_UP), IW * k + 0.2, (PROF_UP + PROF_DN) * k, "url(#gGold)", GOLD_D, 0.08)
    sv.rect(ox, Z(z0 + PROF_UP) + 0.55 * k, IW * k, 1.6 * k, "#FFFFFF", None, extra='opacity=".88"')
    x = ox
    for bay in tier[2]:
        cx = x + bay["w"] * k / 2
        sv.rect(cx - 4.5 * k, Z(z0 + PROF_UP) + 0.7 * k, 9 * k, 1.3 * k, "none", "#BBAFC0", 0.06)
        sv.text(cx, Z(z0 + PROF_UP) + 1.65 * k, "TESTER · عينة تجربة", 0.62 * k, MAUVE, "middle", "cairo", 700)
        x += bay["w"] * k


def draw_front_elevation(sv, ox, oy, k, colour=True):
    """Full front elevation; (ox,oy) = paper position of floor / left outer edge."""
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    # floor shadow
    sv.ellipse(X(W / 2), Z(0) + 0.6, W * k * 0.56, 1.6, "#00000014")
    # display back panel
    sv.rect(X(SIDE), Z(TOP_Z), IW * k, (TOP_Z - DRAWER_TOP) * k, "url(#gBack)")
    # khuzama pattern (laser etched back light)
    sv.add(f'<clipPath id="cpBack{int(ox)}"><rect x="{f(X(SIDE))}" y="{f(Z(TOP_Z))}" width="{f(IW * k)}" height="{f((TOP_Z - DRAWER_TOP) * k)}"/></clipPath>')
    sv.add(f'<g clip-path="url(#cpBack{int(ox)})" opacity=".33">')
    step = 9.0
    r = 0
    zz = DRAWER_TOP + 4
    while zz < TOP_Z:
        xx = SIDE + (step / 2 if r % 2 else 0)
        while xx < W:
            sv.add(f'<use href="#kh" transform="translate({f(X(xx))} {f(Z(zz))}) scale({f(k * 0.55)})"/>')
            xx += step
        zz += step * 0.62
        r += 1
    sv.add("</g>")
    for i, z0 in enumerate(TIER_Z):
        draw_tier_front(sv, X(SIDE), oy, k, z0, TIERS[i])
    # top board profile
    sv.rect(X(SIDE), Z(TOP_Z + PROF_UP), IW * k, (PROF_UP + PROF_DN) * k, "url(#gGold)", GOLD_D, 0.08)
    sv.rect(X(SIDE), Z(TOP_Z - PROF_DN), IW * k, 9 * k, "url(#gWash)")
    # header fascia
    hz0, hz1 = TOP_Z + PROF_UP, H - CAP
    sv.rect(X(SIDE), Z(hz1), IW * k, (hz1 - hz0) * k, "url(#gMauveV)")
    # saudi arch light box
    ax0, ax1 = W / 2 - 34, W / 2 + 34
    az0, az1, rise = hz0 + 3.0, hz1 - 2.5, 8.0
    def arch_path(x0, x1, z0, z1, rise):
        mid = (x0 + x1) / 2
        return (f"M{f(X(x0))},{f(Z(z0))} L{f(X(x0))},{f(Z(z1 - rise))} "
                f"Q{f(X(x0))},{f(Z(z1 - rise * 0.15))} {f(X(mid - 6))},{f(Z(z1 - rise * 0.25))} "
                f"Q{f(X(mid - 1.5))},{f(Z(z1 - rise * 0.2))} {f(X(mid))},{f(Z(z1))} "
                f"Q{f(X(mid + 1.5))},{f(Z(z1 - rise * 0.2))} {f(X(mid + 6))},{f(Z(z1 - rise * 0.25))} "
                f"Q{f(X(x1))},{f(Z(z1 - rise * 0.15))} {f(X(x1))},{f(Z(z1 - rise))} L{f(X(x1))},{f(Z(z0))} Z")
    sv.path(arch_path(ax0 - 1.2, ax1 + 1.2, az0 - 1.2, az1 + 1.2, rise), "url(#gGoldV)")
    sv.path(arch_path(ax0, ax1, az0, az1, rise), "url(#gArch)")
    logo(sv, X(W / 2), Z(az0 + 15.0), 7.0 * k, MAUVE)
    sv.ar(X(W / 2), Z(az0 + 4.8), "صُنع ليعتني بجمالك", 4.1 * k, MAUVE, "middle", 700)
    for sx in (-30, 30):
        sv.add(f'<use href="#spark" transform="translate({f(X(W / 2 + sx))} {f(Z(az0 + 19))}) scale({f(k * 0.9)})"/>')
    # side flower medallions on fascia
    for sx in (SIDE + 7.5, W - SIDE - 7.5):
        sv.add(f'<use href="#kh" transform="translate({f(X(sx))} {f(Z((hz0 + hz1) / 2))}) scale({f(k * 1.6)})" opacity=".95"/>')
    # top cap
    sv.rect(X(-0.6), Z(H), (W + 1.2) * k, CAP * k, "url(#gGold)", GOLD_D, 0.08)
    # side panels
    for x0 in (0, W - SIDE):
        sv.rect(X(x0), Z(H - CAP), SIDE * k, (H - CAP - PLINTH) * k, "url(#gMauve)")
        sv.rect(X(x0 + (SIDE - 0.6 if x0 == 0 else 0)), Z(H - CAP), 0.6 * k, (H - CAP - PLINTH) * k, "url(#gGoldV)")
    # plinth (recessed, champagne)
    sv.rect(X(0.6), Z(PLINTH), (W - 1.2) * k, PLINTH * k, "#3E2E45")
    sv.rect(X(0.6), Z(PLINTH), (W - 1.2) * k, 1.2 * k, "url(#gGold)")
    # outline
    sv.rect(X(0), Z(H), W * k, H * k, "none", LINE, 0.3)


# ---------------------------------------------------------------- section
def draw_tier_section(sv, ox, oy, k, z0, prod=None, detail=False):
    Y = lambda y: ox + y * k
    Z = lambda z: oy - z * k
    # shelf board (cut)
    sv.rect(Y(PROF_Y), Z(z0 + BT), (BACK_Y0 - PROF_Y) * k, BT * k, "url(#hMDF)", LINE, 0.25)
    # front aluminium profile (C-shape)
    sv.path(f"M{f(Y(0))},{f(Z(z0 + PROF_UP))} L{f(Y(PROF_Y))},{f(Z(z0 + PROF_UP))} L{f(Y(PROF_Y))},{f(Z(z0 - PROF_DN))} "
            f"L{f(Y(0))},{f(Z(z0 - PROF_DN))} Z", PROF_FILL, LINE, 0.25)
    sv.path(f"M{f(Y(0.25))},{f(Z(z0 + PROF_UP - 0.5))} L{f(Y(0.25))},{f(Z(z0 + PROF_UP - 2.1))}", "none", "#fff", 0.3)
    # LED in profile (pointing down/back)
    sv.rect(Y(PROF_Y), Z(z0), 1.6 * k, 0.9 * k, "#FFF6D8", LINE, 0.15)
    if detail:
        sv.path(f"M{f(Y(PROF_Y + 0.8))},{f(Z(z0 - 0.9))} l{f(-2.5 * k)},{f(8 * k)} M{f(Y(PROF_Y + 0.8))},{f(Z(z0 - 0.9))} l{f(4 * k)},{f(7.5 * k)}",
                "none", "#E3B94A", 0.15, 'stroke-dasharray="0.8 0.6"')
    # tester tray (slanted corian) on wedge cleat
    t0 = (Y(TRAY_Y0), Z(z0 + PROF_UP))
    t1 = (Y(TRAY_Y1), Z(z0 + PROF_UP + TRAY_RISE))
    nx, nz = -math.sin(math.radians(TRAY_ANG)) * TRAY_T * k, -math.cos(math.radians(TRAY_ANG)) * TRAY_T * k
    sv.poly([t0, t1, (t1[0] + nx, t1[1] + nz), (t0[0] + nx, t0[1] + nz)], "url(#hSolid)", LINE, 0.25)
    sv.poly([(Y(TRAY_Y0 + 1), Z(z0 + BT)), (Y(TRAY_Y1 - 0.4), Z(z0 + BT)), (Y(TRAY_Y1 - 0.4), Z(z0 + PROF_UP + TRAY_RISE - 0.4))],
            "#E9E1EC", LINE, 0.15)
    # back stop lip (acrylic)
    sv.rect(Y(LIP_Y0), Z(z0 + 9.0), (LIP_Y1 - LIP_Y0) * k, (9.0 - BT) * k, "url(#hAcr)", LAV_D, 0.2)
    # deck B riser
    sv.rect(Y(DECKB_Y0), Z(z0 + BT + DECKB_H), (DECKB_Y1 - DECKB_Y0) * k, BT * k, "url(#hMDF)", LINE, 0.22)
    sv.rect(Y(DECKB_Y0), Z(z0 + BT + DECKB_H - BT), BT * k, (DECKB_H - BT) * k, "url(#hMDF)", LINE, 0.18)
    sv.rect(Y(DECKB_Y1 - BT), Z(z0 + BT + DECKB_H - BT), BT * k, (DECKB_H - BT) * k, "url(#hMDF)", LINE, 0.18)
    # acrylic divider (beyond, dashed)
    sv.rect(Y(DECKA_Y0 + 0.5), Z(z0 + BT + 8), (DECKB_Y1 - DECKA_Y0 - 1) * k, 8 * k, "none", LAV_D, 0.15, extra='stroke-dasharray="1 .6"')
    # product silhouettes (dashed)
    if prod:
        tb, th = prod
        sv.rect(Y(DECKA_Y0 + 0.6), Z(z0 + BT + th), (DECKA_Y1 - DECKA_Y0 - 1.2) * k, th * k, "none", PINK, 0.2, extra='stroke-dasharray="1.2 .7"')
        thb = min(th, 17)
        sv.rect(Y(DECKB_Y0 + 0.6), Z(z0 + BT + DECKB_H + thb), (DECKB_Y1 - DECKB_Y0 - 1.2) * k, thb * k, "none", PINK, 0.2, extra='stroke-dasharray="1.2 .7"')


def draw_side_section(sv, ox, oy, k):
    Y = lambda y: ox + y * k
    Z = lambda z: oy - z * k
    # side panel beyond (light fill)
    sv.rect(Y(0), Z(H), D * k, H * k, "#F6F1F7")
    # back board (cut) + light box
    sv.rect(Y(BACK_Y0), Z(H - CAP), (D - BACK_Y0) * k, (H - CAP - PLINTH) * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(LBOX_Y0), Z(TOP_Z), 0.5 * k, (TOP_Z - DRAWER_TOP) * k, "url(#hAcr)", LAV_D, 0.2)
    for z in TIER_Z:
        sv.rect(Y(LBOX_Y0 + 1.2), Z(z + PITCH - 1), 0.9 * k, 0.9 * k, "#FFF6D8", LINE, 0.12)
    sv.rect(Y(LBOX_Y0), Z(TOP_Z), (LBOX_Y1 - LBOX_Y0) * k, (TOP_Z - DRAWER_TOP) * k, "none", LINE, 0.15)
    for i, z0 in enumerate(TIER_Z):
        b = [x for x in TIERS[i][2] if x["kind"] != "tile"][0]
        draw_tier_section(sv, ox, oy, k, z0, (b["bw"], b["bh"]))
    # top board
    sv.rect(Y(PROF_Y), Z(TOP_Z + BT), (BACK_Y0 - PROF_Y) * k, BT * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(0), Z(TOP_Z + PROF_UP), PROF_Y * k, (PROF_UP + PROF_DN) * k, PROF_FILL, LINE, 0.25)
    sv.rect(Y(PROF_Y), Z(TOP_Z), 1.6 * k, 0.9 * k, "#FFF6D8", LINE, 0.15)
    # header light box
    hz0, hz1 = TOP_Z + BT, H - CAP
    sv.rect(Y(0), Z(hz1), 1.0 * k, (hz1 - hz0 - 0.5) * k, "url(#hAcr)", LAV_D, 0.2)    # face acrylic
    sv.rect(Y(1.0), Z(hz1), (HEADER_BOX - 1) * k, (hz1 - hz0 - 0.5) * k, "none", LINE, 0.18)
    sv.rect(Y(HEADER_BOX), Z(hz1), BT * k, (hz1 - hz0) * k, "url(#hMDF)", LINE, 0.2)
    for zz in (hz0 + 6, hz0 + 17, hz0 + 28):
        sv.rect(Y(HEADER_BOX - 1.2), Z(zz), 0.9 * k, 0.9 * k, "#FFF6D8", LINE, 0.12)
    sv.rect(Y(26), Z(hz0 + 10), 12 * k, 4 * k, "#DDD", LINE, 0.15)       # LED driver
    sv.text(Y(32), Z(hz0 + 10) - 1.0, "24V DRIVER", 1.6, INK, "middle", weight=600)
    sv.rect(Y(-0.3), Z(H), (D + 0.3) * k, CAP * k, "url(#gGold)", LINE, 0.25)
    # plinth + levelling feet
    sv.rect(Y(3), Z(PLINTH), (D - 6) * k, (PLINTH - 2) * k, "#3E2E45", LINE, 0.2)
    sv.rect(Y(3), Z(PLINTH), 0.4 * k, (PLINTH - 2) * k, "url(#gGold)")
    for y in (6, D - 6):
        sv.rect(Y(y - 1), Z(2), 2 * k, 2 * k, "#888", LINE, 0.12)
        sv.rect(Y(y - 1.8), Z(0.4), 3.6 * k, 0.4 * k, "#555")
    # outline + floor
    sv.rect(Y(0), Z(H), D * k, H * k, "none", LINE, 0.35)
    sv.line(Y(-8), Z(0), Y(D + 8), Z(0), LINE, 0.35)
    for i in range(30):
        x = Y(-8) + i * 2.2 * k
        if x < Y(D + 8) - 2:
            sv.line(x, Z(0), x - 2, Z(0) + 2, LINE, 0.12)


# ---------------------------------------------------------------- plan section of tier T5
def draw_plan(sv, ox, oy, k, tier):
    """Plan at tier level; ox,oy = paper front-left outer corner. y depth goes up the page."""
    X = lambda x: ox + x * k
    Yp = lambda y: oy - y * k
    sv.rect(X(0), Yp(D), W * k, D * k, "#FBF8FB", LINE, 0.3)
    for x0 in (0, W - SIDE):
        sv.rect(X(x0), Yp(D), SIDE * k, D * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(X(SIDE), Yp(D), IW * k, (D - BACK_Y0) * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(X(SIDE), Yp(LBOX_Y1), IW * k, (LBOX_Y1 - LBOX_Y0) * k, "url(#hAcr)", LAV_D, 0.15)
    sv.rect(X(SIDE), Yp(PROF_Y), IW * k, PROF_Y * k, PROF_FILL, LINE, 0.2)
    sv.rect(X(SIDE), Yp(TRAY_Y1), IW * k, (TRAY_Y1 - TRAY_Y0) * k, "#FFFFFF", LINE, 0.2)
    sv.rect(X(SIDE), Yp(LIP_Y1), IW * k, (LIP_Y1 - LIP_Y0) * k, LAV_L, LAV_D, 0.12)
    sv.rect(X(SIDE), Yp(TRAY_Y0 + BAND * math.cos(math.radians(TRAY_ANG))), IW * k, BAND * math.cos(math.radians(TRAY_ANG)) * k, LAV_XL, None)
    sv.rect(X(SIDE), Yp(DECKB_Y1), IW * k, (DECKB_Y1 - DECKB_Y0) * k, "#F3ECF6", LINE, 0.15)
    x = SIDE
    for bay in tier[2]:
        cx = x + bay["w"] / 2
        if bay["kind"] == "tile":
            ty = TRAY_Y1 - 1.6
            sv.rect(X(cx - bay["pw"] / 2), Yp(ty + 0.8), bay["pw"] * k, 0.8 * k, "url(#hAcr)", LINE, 0.2)
            sv.rect(X(cx - bay["pw"] / 2), Yp(DECKB_Y1), bay["pw"] * k, (DECKB_Y1 - DECKA_Y0) * k, "#EFE9F2", LAV_D, 0.15, extra='stroke-dasharray="1 .6"')
            sv.text(X(cx), Yp(10), "CAMPAIGN", 1.8, MAUVE, "middle", weight=700, ls=0.2)
            sv.text(X(cx), Yp(10) + 2.4, "TILE 120×150", 1.6, MAUVE, "middle")
            sv.text(X(cx), Yp(30), "BACK-UP", 1.6, LAV_D, "middle", weight=600)
            sv.text(X(cx), Yp(30) + 2.2, "STOCK", 1.6, LAV_D, "middle", weight=600)
            if x > SIDE:
                sv.line(X(x), Yp(DECKA_Y0), X(x), Yp(DECKB_Y1), LAV_D, 0.35)
            x += bay["w"]
            continue
        # palette tester pocket
        cw, ch = bay["pw"] + 0.4, (bay["ph"] + 0.4) * math.cos(math.radians(TRAY_ANG))
        py0 = TRAY_Y0 + BAND * math.cos(math.radians(TRAY_ANG))
        sv.rect(X(cx - cw / 2), Yp(py0 + ch), cw * k, ch * k, "#F1EAEC", LINE, 0.15, rx=0.6)
        sv.rect(X(cx - cw / 2 + 0.4), Yp(py0 + ch - 0.4), (cw - 0.8) * k, (ch - 0.8) * k, bay["tcol"], "#00000050", 0.1)
        for j in range(5):
            for r_ in range(3):
                sv.rect(X(cx - cw / 2 + 1.4 + j * (cw - 2.4) / 5), Yp(py0 + ch - 1.4 - r_ * (ch - 2.4) / 3), (cw - 4.4) / 5 * k, (ch - 4.4) / 3 * k,
                        ["#E9C2B5", "#C98B76", "#8E5A4A", "#DDA3B8", "#B2766F"][(j + r_) % 5], "#00000030", 0.05)
        sv.circle(X(cx + cw / 2 - 1.2), Yp(py0 + 0.9), 0.35 * k, "#999")   # magnet
        # boxes on edge: deck A and B
        for (y0, y1) in ((DECKA_Y0, DECKA_Y1), (DECKB_Y0, DECKB_Y1)):
            yy = y0 + 0.5
            while yy + bay["bd"] <= y1 - 0.3:
                sv.rect(X(cx - bay["bw"] / 2), Yp(yy + bay["bd"]), bay["bw"] * k, bay["bd"] * k, bay["col"], "#00000055", 0.08)
                yy += bay["bd"] + 0.15
        if x > SIDE:
            sv.line(X(x), Yp(DECKA_Y0), X(x), Yp(DECKB_Y1), LAV_D, 0.35)
        x += bay["w"]



# ---------------------------------------------------------------- sheet texts (overridable)
LEGEND = [
    ("E1 MDF 18 mm, sides doubled 36 + 4 mm; matt PU lacquer Mauve #654A70", "هيكل MDF مقاوم للرطوبة ١٨مم، دهان بولي يوريثان مطفي موف"),
    ("Shelf boards MDF 18 mm, satin lacquer Lavender #E7DAEC", "أرفف MDF ١٨مم دهان ساتان لافندر فاتح"),
    ("Tester tray 12 mm solid surface (Corian) ivory, CNC cups, UV-print names", "صينية تستر كوريان عاجي ١٢مم، فتحات CNC وطباعة UV للأسماء"),
    ("Tester cup rings 3 mm rose-gold mirror acrylic + magnet / anti-theft cable", "حلقات تستر أكريليك مرآة روز جولد ٣مم + مغناطيس/سلك حماية"),
    ("Front profile 50 mm anodised aluminium, brushed champagne, price-strip channel", "بروفايل ألومنيوم ٥٠مم شامبين مصقول مع مجرى الأسعار"),
    ("LED 24 V, 4000 K, CRI ≥ 95, 10 W/m in profile, diffused", "إضاءة LED مخفية ٤٠٠٠ كلفن CRI≥95 داخل البروفايل"),
    ("Back light box: 5 mm opal acrylic, laser-etched Khuzama pattern, edge-lit", "خلفية مضيئة أكريليك أوبال ٥مم بنقش الخزامى محفور ليزر"),
    ("Tray back-stop + bay dividers 3 mm clear acrylic, adjustable track", "مصد خلفي وفواصل أكريليك شفاف ٣مم قابلة للتحريك"),
    ("Rear stock riser +50 mm, MDF lacquered (second row reads above first)", "ريزر خلفي ٥سم لصف المخزون الثاني"),
]
NOTES = [
    "فقط صواني التستر مائلة ٢٠°، والمنتجات خلفها بالكراتين الأصلية وواقفة مستقيمة على صفين (الصف الثاني مرفوع ٥ سم).",
    "التستر من منتجاتنا الفعلية: حلقة روز جولد لكل درجة + اسم المنتج مطبوع عربي/إنجليزي على الصينية + شريط سعر.",
    "الأبعاد والترتيب حسب تصميم كارا دو: هيدر ٣٧ سم + ٦ أرفف × ٣٣٫٥ سم + قاعدة ١٠ سم، ونفس ترتيب المنتجات وعرض الخانات.",
    "إضاءة مخفية دافئة ٤٠٠٠ كلفن تحت كل رف + خلفية مضيئة بنقش الخزامى + هيدر بقوس سعودي — بدون أي عناصر AI.",
    "الفواصل الأكريليك على مجرى قابل للتحريك لتغيير عرض كل خانة حسب عدد الدرجات النهائية.",
    "فتحات التستر بحلقات أكريليك قابلة للتغيير، فلو اختلف مقاس العبوة الفعلية يتغير الإنسيرت بدون تغيير الصينية.",
]
REQ = [
    "١. القائمة النهائية للمنتجات (SKU) لكل رف + عدد الدرجات لكل منتج (يحدد عدد فتحات التستر).",
    "٢. كرتونة فعلية واحدة من كل منتج لتأكيد المقاسات المأخوذة من التصميم قبل التفريز.",
    "٣. مقاسات التستر نفسه (قطر العبوة/الغطاء، أبعاد الباليت مفتوحة) لتفصيل فتحات CNC.",
    "٤. ملف الشعار الرسمي فيكتور (AI / SVG / PDF) — الشعار في المخطط تقريبي فقط.",
    "٥. أسماء المنتجات الرسمية عربي/إنجليزي كما تُطبع على الصينية، وأسعار شريط السعر.",
    "٦. صور المنتجات بالكرتون + صور التسترات (خلفية بيضاء) لملف الطباعة والتقديم.",
    "٧. تأكيد ألوان الهوية بدرجات Pantone / RAL المعتمدة لدى المصنع.",
    "٨. مكان العرض (داخل مول/صيدلية) ونوع الكهرباء المتاحة ٢٢٠V لتحديد المحوّل.",
]


# ---------------------------------------------------------------- sheet frame
A1W, A1H = 841.0, 594.0


def frame(sv, sheet_no, title_en, title_ar, scale_txt):
    sv.rect(0, 0, A1W, A1H, "#FFFFFF")
    sv.rect(10, 10, A1W - 20, A1H - 20, "none", INK, 0.7)
    sv.rect(12, 12, A1W - 24, A1H - 24, "none", INK, 0.2)
    # grid refs
    for i in range(8):
        x = 12 + (A1W - 24) * (i + 0.5) / 8
        sv.text(x, 11.3, str(i + 1), 1.8, INK, "middle")
        sv.text(x, A1H - 10.4, str(i + 1), 1.8, INK, "middle")
    for i, c in enumerate("ABCDEF"):
        y = 12 + (A1H - 24) * (i + 0.5) / 6
        sv.text(11, y, c, 1.8, INK, "middle")
        sv.text(A1W - 11, y, c, 1.8, INK, "middle")
    # title block
    x0, y0, w, h = A1W - 12 - 300, A1H - 12 - 66, 300, 66
    sv.rect(x0, y0, w, h, "#FFFFFF", INK, 0.5)
    sv.rect(x0, y0, 92, h, MAUVE)
    logo(sv, x0 + 44, y0 + 30, 9.5, IVORY)
    sv.ar(x0 + 46, y0 + 48, "صُنع ليعتني بجمالك", 4.6, LAV_L, "middle", 600)
    sv.text(x0 + 46, y0 + 58, "RETAIL FIXTURE PROGRAMME", 2.4, LAV, "middle", ls=0.5)
    cx = x0 + 96
    sv.text(cx, y0 + 9, "PROJECT", 2.0, "#8A7F90", ls=0.4)
    sv.text(cx, y0 + 16.5, PROJECT_EN, 4.2, INK, weight=700)
    sv.ar(x0 + w - 4, y0 + 24, "وحدة عرض أرضية فاخرة — كارا دو", 4.4, MAUVE, "right", 700)
    sv.line(cx, y0 + 28, x0 + w - 3, y0 + 28, INK, 0.2)
    sv.text(cx, y0 + 34, "DRAWING", 2.0, "#8A7F90", ls=0.4)
    sv.text(cx, y0 + 41, title_en, 3.8, INK, weight=700)
    sv.ar(x0 + w - 4, y0 + 41, title_ar, 3.8, MAUVE, "right", 700)
    sv.line(cx, y0 + 45, x0 + w - 3, y0 + 45, INK, 0.2)
    cells = [("SCALE", scale_txt), ("UNITS", "cm"), ("SHEET", f"{sheet_no:02d} / {NSHEETS:02d}"),
             ("REV", "A — client review"), ("DATE", "30.11.2026")]
    cw = (w - 96 - 3) / len(cells)
    for i, (a, b) in enumerate(cells):
        xx = cx + i * cw
        if i:
            sv.line(xx - 2, y0 + 45, xx - 2, y0 + h, INK, 0.2)
        sv.text(xx, y0 + 51, a, 2.0, "#8A7F90", ls=0.4)
        sv.text(xx, y0 + 59, b, 3.2 if len(b) < 10 else 2.6, INK, weight=700)
    # colour swatches strip
    sw = [(IVORY, "Ivory #FAF7F8"), (LAV, "Lavender #D0B9D9"), (MAUVE, "Mauve #654A70"), (PINK, "Kara Pink #DD4E94"), (GOLD, "Champagne gold")]
    for i, (c, n) in enumerate(sw):
        xx = x0 + i * 60
        sv.rect(xx, y0 - 9, 6, 6, c, INK, 0.15)
        sv.text(xx + 7.5, y0 - 4.6, n, 2.2, INK)


def view_title(sv, x, y, num, en, ar, scale):
    sv.circle(x, y, 5.2, "none", INK, 0.45)
    sv.line(x - 5.2, y, x + 5.2, y, INK, 0.3)
    sv.text(x, y - 1.2, num, 3.2, INK, "middle", weight=700)
    sv.text(x, y + 3.6, "S1" if num in "ABCD" else "", 2.0, INK, "middle")
    sv.text(x + 8, y - 0.6, en, 4.2, INK, weight=700)
    sv.line(x + 8, y + 1.2, x + 8 + max(len(en) * 2.7, 50), y + 1.2, INK, 0.45)
    sv.text(x + 8, y + 5.6, scale, 2.6, "#6B6070")
    sv.ar(x + 8, y + 11.2, ar, 3.2, MAUVE, "left", 700)


def wrap(svg_body, extra_css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{f(A1W)}mm" height="{f(A1H)}mm" viewBox="0 0 {f(A1W)} {f(A1H)}">'
            f'<style>{font_css()}{extra_css}</style>{defs()}{svg_body}</svg>')


# ================================================================= SHEET 1
def sheet1():
    sv = Svg()
    frame(sv, 1, "General Arrangement — Elevation, Section, Plan, Details", "المخطط العام — واجهة، قطاع، مسقط، تفاصيل", "1:5 / 1:2.5 @A1")
    k = 2.0       # 1:5 -> 2 mm per cm
    ox, oy = 78.0, 556.0
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    draw_front_elevation(sv, ox, oy, k)
    view_title(sv, 40, 30, "A", "FRONT ELEVATION", "الواجهة الأمامية", "SCALE 1:5")
    # dims - width
    dim_h(sv, X(0), X(W), Z(H) - 12, Z(H), "112")
    dim_h(sv, X(SIDE), X(W - SIDE), Z(H) - 5, Z(H - CAP), "104 (internal)")
    dim_h(sv, X(0), X(SIDE), Z(0) + 9, Z(0), "4", above=False)
    dim_h(sv, X(W - SIDE), X(W), Z(0) + 9, Z(0), "4", above=False)
    # dims - height chain (right)
    chain = [0, PLINTH] + TIER_Z[1:] + [TOP_Z, H]
    xr = X(W) + 12
    for a, b in zip(chain[:-1], chain[1:]):
        dim_v(sv, Z(a), Z(b), xr, X(W), fmt(b - a), left=False)
    dim_v(sv, Z(0), Z(H), X(W) + 26, X(W), "248", left=False)
    # tier tags (left)
    for i, z0 in enumerate(TIER_Z):
        zc = Z(z0 + PITCH / 2)
        sv.rect(X(0) - 17, zc - 3, 11, 6, MAUVE, rx=1)
        sv.text(X(0) - 11.5, zc + 1.1, TIERS[i][0], 3.0, "#fff", "middle", weight=700)
        sv.text(X(0) - 11.5, zc + 6.2, f"+{fmt(z0 + PROF_UP)}", 2.0, DIM, "middle")
    sv.line(X(0), Z(155), X(W + 4), Z(155), PINK, 0.25, "2 1.2")
    sv.text(X(W) + 1.5, Z(155) - 1.0, "EYE LEVEL 155", 1.7, PINK, weight=700)
    sv.ar(X(W) + 1.5, Z(155) + 2.8, "مستوى النظر", 1.9, PINK, "left")
    sv.text(X(W / 2), Z(0) + 20, "Section line A–A → sheet view B", 2.2, "#6B6070", "middle")

    # ---- B: side section
    sx, sy = 400.0, 556.0
    draw_side_section(sv, sx, sy, k)
    view_title(sv, 372, 30, "B", "SECTION A–A", "قطاع جانبي", "SCALE 1:5")
    Y = lambda y: sx + y * k
    dim_h(sv, Y(0), Y(D), Z(H) - 12, Z(H), "49")
    dim_h(sv, Y(0), Y(HEADER_BOX), Z(H) - 5, Z(H - CAP), "12")
    dim_v(sv, Z(0), Z(H), Y(D) + 24, Y(D), "248", left=False)
    for a, b in ((0, PLINTH), (TOP_Z, H)):
        dim_v(sv, Z(a), Z(b), Y(D) + 12, Y(D), fmt(b - a), left=False)
    # detail callout circle on tier T3
    zc = TIER_Z[2] + 10
    sv.circle(Y(22), Z(zc), 34, "none", PINK, 0.35, 'stroke-dasharray="2 1"')
    sv.text(Y(22) + 26, Z(zc) - 26, "C", 4, PINK, weight=700)
    for i, z0 in enumerate(TIER_Z):
        sv.text(Y(-3), Z(z0 + PITCH / 2), TIERS[i][0], 2.6, MAUVE, "end", weight=700)

    # ---- C: tier detail 1:2.5
    k2 = 4.0
    dx, dy = 584.0, 206.0
    z0 = 0.0
    view_title(sv, 520, 30, "C", "DETAIL — TIER SECTION", "تفصيلة الرف", "SCALE 1:2.5")
    Yd = lambda y: dx + y * k2
    Zd = lambda z: dy - z * k2
    # side backdrop
    sv.add(f'<clipPath id="cpDet"><rect x="{f(Yd(-12))}" y="{f(Zd(PITCH + 3))}" width="{f((D + 14) * k2)}" height="{f((PITCH + 6) * k2)}"/></clipPath><g clip-path="url(#cpDet)">')
    sv.rect(Yd(0), Zd(PITCH + 3), D * k2, (PITCH + 6) * k2, "#F8F4F9")
    sv.rect(Yd(BACK_Y0), Zd(PITCH + 3), (D - BACK_Y0) * k2, (PITCH + 6) * k2, "url(#hMDF)", LINE, 0.25)
    sv.rect(Yd(LBOX_Y0), Zd(PITCH + 3), 0.5 * k2, (PITCH + 6) * k2, "url(#hAcr)", LAV_D, 0.2)
    sv.rect(Yd(LBOX_Y0 + 1.2), Zd(PITCH - 1), 0.9 * k2, 0.9 * k2, "#FFF6D8", LINE, 0.15)
    draw_tier_section(sv, dx, dy, k2, 0.0, (3.0, 11.0), detail=True)
    draw_tier_section(sv, dx, dy, k2, PITCH, None, detail=True)
    sv.add("</g>")
    # break lines
    for zz in (PITCH + 3.0, -3.0):
        sv.path(f"M{f(Yd(-1))},{f(Zd(zz))} L{f(Yd(20))},{f(Zd(zz))} l1.5,-2 l2,4 l1.5,-2 L{f(Yd(D + 1))},{f(Zd(zz))}", "none", INK, 0.2)
    # tester on tray (wand) dashed
    ang = math.radians(TRAY_ANG)
    by = TRAY_Y0 + 6.0
    bz = PROF_UP + (by - TRAY_Y0) * math.tan(ang)
    sv.add(f'<g transform="rotate(0)"><rect x="{f(Yd(by - 1.2))}" y="{f(Zd(bz + 9.5))}" width="{f(2.4 * k2)}" height="{f(9.5 * k2)}" '
           f'fill="none" stroke="{PINK}" stroke-width=".25" stroke-dasharray="1.2 .7" rx="1"/></g>')
    sv.ellipse(Yd(by), Zd(bz + 0.2), 1.9 * k2, 0.35 * k2, GOLD, LINE, 0.12)
    sv.text(Yd(by) + 6, Zd(bz + 10.5), "TESTER", 2.2, PINK, weight=700)
    sv.text(Yd(DECKA_Y0 + 7), Zd(BT + 12.5), "STOCK — boxed, upright", 2.2, PINK, "middle", weight=700)
    sv.ar(Yd(DECKA_Y0 + 7), Zd(BT + 15.2), "مخزون بالكرتون — واقف", 2.4, PINK, "middle", 700)
    sv.text(Yd(DECKB_Y0 + 6.6), Zd(BT + DECKB_H + 18.6), "STOCK row 2 (+5 riser)", 2.2, PINK, "middle", weight=700)
    # angle mark
    cxp, czp = Yd(TRAY_Y0), Zd(PROF_UP)
    r = 9 * k2 * 0.6
    sv.path(f"M{f(cxp + r)},{f(czp)} A{f(r)},{f(r)} 0 0 0 {f(cxp + r * math.cos(ang))},{f(czp - r * math.sin(ang))}", "none", DIM, 0.2)
    sv.line(cxp, czp, cxp + r * 1.25, czp, DIM, 0.13, "1 .6")
    sv.text(cxp + r + 1.5, czp - 2.6, "20°", 3.0, DIM, weight=700)
    # dims
    yb = Zd(-3) + 9
    pts = [0, PROF_Y, TRAY_Y1, LIP_Y1, DECKA_Y1, DECKB_Y1, LBOX_Y1, D]
    for a, b in zip(pts[:-1], pts[1:]):
        dim_h(sv, Yd(a), Yd(b), yb, Zd(-3) + 2, fmt(b - a), size=2.4, above=False if (b - a) < 3 else True)
    dim_h(sv, Yd(0), Yd(D), yb + 9, None, "49", size=2.6)
    xr = Yd(D) + 10
    for a, b in ((0, BT), (BT, BT + DECKB_H), (BT + DECKB_H, PITCH)):
        dim_v(sv, Zd(a), Zd(b), xr, Yd(D), fmt(b - a), size=2.4, left=False)
    dim_v(sv, Zd(0), Zd(PITCH), xr + 10, Yd(D), fmt(PITCH) + " pitch", size=2.4, left=False)
    dim_v(sv, Zd(-PROF_DN), Zd(PROF_UP), Yd(0) - 8, Yd(0), "5", size=2.4)
    dim_v(sv, Zd(BT), Zd(PITCH - PROF_DN), Yd(DECKA_Y0 + 2), None, fmt(PITCH - PROF_DN - BT) + " clear", size=2.2, left=False)
    dim_v(sv, Zd(BT + DECKB_H), Zd(PITCH), Yd(DECKB_Y1 - 2), None, fmt(PITCH - BT - DECKB_H) + " clear", size=2.2, left=True)
    # leaders
    L = [((Yd(1.2), Zd(-1.2)), (Yd(-8), Zd(-6)), 5),
         ((Yd(PROF_Y + 0.8), Zd(0.45)), (Yd(-8), Zd(4)), 6),
         ((Yd(9), Zd(PROF_UP + 2.8)), (Yd(4), Zd(20)), 3),
         ((Yd(by), Zd(bz + 0.2)), (Yd(-8), Zd(14)), 4),
         ((Yd(LIP_Y0 + 0.3), Zd(7)), (Yd(14), Zd(24)), 8),
         ((Yd(24), Zd(BT * 0.5)), (Yd(24), Zd(-6)), 2),
         ((Yd(38), Zd(BT + DECKB_H - 0.5)), (Yd(38), Zd(-6)), 9),
         ((Yd(LBOX_Y0 + 0.25), Zd(20)), (Yd(D) + 30, Zd(26)), 7),
         ((Yd(BACK_Y0 + 0.9), Zd(12)), (Yd(D) + 30, Zd(16)), 1)]
    for (a, b, n) in L:
        leader(sv, a[0], a[1], b[0], b[1], n)

    # ---- D: plan at T5
    view_title(sv, 520, 300, "D", PLAN_TITLE, PLAN_TITLE_AR, "SCALE 1:5")
    px, py = 560.0, 432.0
    draw_plan(sv, px, py, k, TIERS[PLAN_TIER])
    Xp = lambda x: px + x * k
    Yp = lambda y: py - y * k
    xx = SIDE
    for bay in TIERS[PLAN_TIER][2]:
        dim_h(sv, Xp(xx), Xp(xx + bay["w"]), Yp(D) - 5, Yp(D), fmt(bay["w"]), size=2.3)
        xx += bay["w"]
    dim_h(sv, Xp(0), Xp(W), Yp(D) - 12, Yp(D), "112", size=2.4)
    yl = Xp(W) + 6
    for a, b in ((0, PROF_Y), (PROF_Y, TRAY_Y1), (TRAY_Y1, DECKA_Y1), (DECKA_Y1, DECKB_Y1), (DECKB_Y1, D)):
        dim_v(sv, Yp(a), Yp(b), yl, Xp(W), fmt(b - a), size=2.1, left=False)
    dim_v(sv, Yp(0), Yp(D), yl + 9, Xp(W), "49", size=2.3, left=False)
    sv.text(Xp(W / 2), Yp(0) + 6, "FRONT / الواجهة", 2.4, MAUVE, "middle", weight=700)
    sv.ar(Xp(-2), Yp(11), "تستر مائل ٢٠°", 2.4, MAUVE, "right")
    sv.ar(Xp(-2), Yp(26.5), "مخزون صف ١", 2.4, MAUVE, "right")
    sv.ar(Xp(-2), Yp(38.5), "مخزون صف ٢", 2.4, MAUVE, "right")

    # ---- legend
    lx, ly = 520.0, 452.0
    sv.text(lx, ly, "MATERIALS & FINISHES", 3.4, INK, weight=700, ls=0.3)
    sv.ar(lx + 300, ly, "الخامات والتشطيبات", 3.6, MAUVE, "right", 700)
    sv.line(lx, ly + 1.6, lx + 300, ly + 1.6, INK, 0.3)
    items = LEGEND
    sp = min(5.6, (503.0 - ly - 7.0) / max(1, len(items) - 1))
    for i, (en, ar) in enumerate(items):
        yy = ly + 7.0 + i * sp
        bubble(sv, lx + 2.2, yy - 1.0, i + 1, 2.0)
        sv.text(lx + 6, yy, en.replace("E1 ", ""), 2.25, INK)
        sv.ar(lx + 300, yy, ar, 2.3, MAUVE, "right", 600)
    return wrap("".join(sv.e))


def draw_tray_plan(sv, ox, oy, k, tier):
    """Developed (flat) CNC plan of a tester tray. ox,oy = paper front-left corner."""
    L = (TRAY_Y1 - TRAY_Y0) / math.cos(math.radians(TRAY_ANG))
    X = lambda x: ox + x * k
    Yp = lambda y: oy - y * k
    sv.rect(X(0), Yp(L), IW * k, L * k, "#FFFFFF", LINE, 0.3)
    sv.rect(X(0), Yp(BAND), IW * k, BAND * k, LAV_XL, None)
    sv.line(X(0), Yp(BAND), X(IW), Yp(BAND), LAV_D, 0.12, "1 .6")
    hy = L * 0.62
    x = 0.0
    for j, b in enumerate(tier[2]):
        if j:
            sv.line(X(x), Yp(L), X(x), Yp(0), LAV_D, 0.15, "1.5 .8")
        cx = x + b["w"] / 2
        sv.text(X(cx), Yp(1.3), b["en"].upper(), 1.5, MAUVE, "middle", weight=600, ls=0.2)
        sv.ar(X(cx), Yp(0.25), b["ar"], 1.7, MAUVE, "middle", 600)
        pos = [x + b["w"] * (i + 0.5) / b["n"] for i in range(b["n"])]
        c = cup_spec(b)
        for px in pos:
            if c[0] == "rect":
                cw, ch = c[1], c[2]
                cy = BAND + 0.3 + ch / 2 if b["kind"] == "palette" else hy
                sv.rect(X(px - cw / 2), Yp(cy + ch / 2), cw * k, ch * k, "url(#hAcr)", LINE, 0.22, rx=0.8)
                lbl = f"POCKET {int(cw * 10)}×{int(ch * 10)} d4"
            elif c[0] == "heart":
                hy2 = min(hy, L - c[1] / 2 - 0.5)
                sv.circle(X(px), Yp(hy2), c[1] / 2 * k, "url(#hAcr)", LINE, 0.22)
                lbl = f"POCKET Ø{int(c[1] * 10)} d4"
            else:
                d = c[1]
                pocket = c[2] == "POCKET"
                hy2 = min(hy, L - d / 2 - 0.5)
                sv.circle(X(px), Yp(hy2), d / 2 * k, "url(#hAcr)" if pocket else "#FFFFFF", LINE, 0.22)
                if not pocket:
                    sv.circle(X(px), Yp(hy2), (d / 2 + 0.5) * k, "none", GOLD_D, 0.25)
                lbl = (f"POCKET Ø{int(round(d * 10))} d4" if pocket else f"Ø{int(round(d * 10))} THRU")
                sv.line(X(px) - 1.2, Yp(hy2), X(px) + 1.2, Yp(hy2), LINE, 0.1)
                sv.line(X(px), Yp(hy2) - 1.2, X(px), Yp(hy2) + 1.2, LINE, 0.1)
        sv.text(X(cx), Yp(L) + 2.6, lbl, 1.6, DIM, "middle", weight=600)
        x += b["w"]
    dim_h(sv, X(0), X(IW), Yp(L) - 8, Yp(L), fmt(IW), size=2.3)
    dim_v(sv, Yp(0), Yp(L), X(IW) + 7, X(IW), fmt(L), size=2.2, left=False)
    dim_v(sv, Yp(0), Yp(hy), X(IW) + 14, X(IW), fmt(hy), size=2.2, left=False)
    dim_v(sv, Yp(0), Yp(BAND), X(0) - 6, X(0), fmt(BAND), size=2.0)


# ================================================================= SHEET 2
def sheet2():
    sv = Svg()
    frame(sv, 2, "Planogram — Tier Layout & Product Schedule", "توزيع المنتجات على الأرفف وجدول المنتجات", "1:5 @A1")
    k = 2.0
    ox = 62.0
    view_title(sv, 40, 30, "E", "PLANOGRAM — TIERS T6 → T1", "توزيع المنتجات (من الأعلى للأسفل)", "SCALE 1:5 — testers slanted 20°, boxed stock upright behind")
    y = 46.0
    gap = 2.5
    for idx in range(NT - 1, -1, -1):
        t = TIERS[idx]
        z0 = TIER_Z[idx]
        top = y
        oy = top + (PITCH + PROF_DN) * k + z0 * k   # paper y of z=0 for this tier box
        Z = lambda z: oy - z * k
        # tier frame
        sv.rect(ox - SIDE * k, Z(z0 + PITCH + PROF_UP), SIDE * k, (PITCH + PROF_UP + PROF_DN) * k, "url(#gMauve)")
        sv.rect(ox + IW * k, Z(z0 + PITCH + PROF_UP), SIDE * k, (PITCH + PROF_UP + PROF_DN) * k, "url(#gMauve)")
        sv.rect(ox, Z(z0 + PITCH - PROF_DN), IW * k, (PITCH - PROF_DN - PROF_UP) * k, "url(#gBack)")
        draw_tier_front(sv, ox, oy, k, z0, t, detail=True)
        sv.rect(ox, Z(z0 + PITCH + PROF_UP), IW * k, (PROF_UP + PROF_DN) * k, PROF_FILL, GOLD_D, 0.08)
        # tier label
        sv.rect(ox - SIDE * k - 16, Z(z0 + PITCH / 2) - 4, 12, 8, MAUVE, rx=1.2)
        sv.text(ox - SIDE * k - 10, Z(z0 + PITCH / 2) + 1.3, t[0], 3.6, "#fff", "middle", weight=700)
        sv.text(ox - SIDE * k - 10, Z(z0 + PITCH / 2) + 8, f"+{fmt(z0 + PROF_UP)}", 2.2, DIM, "middle", weight=600)
        sv.ar(ox + IW * k + SIDE * k + 3, Z(z0 + PITCH - 3), t[1].split(" · ")[0], 3.4, MAUVE, "left", 700)
        sv.text(ox + IW * k + SIDE * k + 3, Z(z0 + PITCH - 7.2), t[1].split(" · ")[1], 2.4, INK, weight=600)
        # bay dims
        xx = ox
        for bay in t[2]:
            dim_h(sv, xx, xx + bay["w"] * k, Z(z0 - PROF_DN) + 5.5, Z(z0 - PROF_DN), fmt(bay["w"]), size=2.2, above=True)
            xx += bay["w"] * k
        y = Z(z0 - PROF_DN) + gap + 5.5
    # ---- schedule table
    tx, ty = 372.0, 40.0
    sv.text(tx, ty, "PRODUCT SCHEDULE", 4.0, INK, weight=700, ls=0.3)
    sv.ar(tx + 450, ty, "جدول المنتجات", 4.2, MAUVE, "right", 700)
    cols = [("TIER", 11), ("PRODUCT", 40), ("المنتج", 30), ("BAY cm", 14), ("TESTERS", 15), ("TRAY CUT-OUT", 31),
            ("PRODUCT W×H", 23), ("BOX W×H×D*", 27), ("FACINGS", 22), ("PER BAY", 16), ("✓", 8)]
    tw = sum(c[1] for c in cols)
    sc = 450 / tw
    cols = [(c, w * sc) for c, w in cols]
    yy = ty + 6
    sv.rect(tx, yy, 450, 7, MAUVE)
    xx = tx
    for c, w in cols:
        if c == "المنتج":
            sv.ar(xx + w - 1.5, yy + 4.9, c, 2.5, "#fff", "right", 700)
        else:
            sv.text(xx + 1.5, yy + 4.7, c, 2.1, "#fff", weight=700)
        xx += w
    yy += 7
    row = 0
    for idx in range(NT - 1, -1, -1):
        t = TIERS[idx]
        for j, b in enumerate(t[2]):
            fill = "#FFFFFF" if row % 2 == 0 else LAV_XL
            sv.rect(tx, yy, 450, ROW_H, fill)
            if b["kind"] == "tile":
                vals = [t[0] if j == 0 else "", b["en"], b["ar"], fmt(b["w"]), "—", "slot 124×8 + magnet",
                        f'{fmt(b["pw"])}×{fmt(b["ph"])}', "—", "back-up stock", "—", "☐"]
                xx = tx
                for (c, w), v in zip(cols, vals):
                    if c == "المنتج":
                        sv.ar(xx + w - 1.5, yy + 4.4, v, 2.4, PINK, "right", 700)
                    else:
                        sv.text(xx + 1.5, yy + 4.3, v, 2.2, PINK if c == "PRODUCT" else INK, weight=700 if c in ("TIER", "PRODUCT") else 500)
                    xx += w
                yy += ROW_H
                row += 1
                continue
            na = max(1, int((b["w"] - 1.5) // (b["bw"] + 0.8)))
            nb = max(1, int((b["w"] - 1.5) // (b["bw"] + 0.4)))
            depth = max(1, int((DECKA_Y1 - DECKA_Y0 - 0.6) // (b["bd"] + 0.15)))
            depthb = max(1, int((DECKB_Y1 - DECKB_Y0 - 0.6) // (b["bd"] + 0.15)))
            per = na * depth + nb * depthb
            c = cup_spec(b)
            ctxt = (f"pocket {int(c[1] * 10)}×{int(c[2] * 10)}" if c[0] == "rect" else
                    f"pocket Ø{int(round(c[1] * 10))}" if c[2] == "POCKET" else f"ring cup Ø{int(round(c[1] * 10))}")
            vals = [t[0] if j == 0 else "", b["en"], b["ar"], fmt(b["w"]), str(b["n"]), ctxt,
                    f'{fmt(b["pw"])}×{fmt(b["ph"])}', f'{fmt(b["bw"])}×{fmt(b["bh"])}×{fmt(b["bd"])}', f"{na}+{nb} / {depth}+{depthb} deep", f"≈{per}", "☐"]
            xx = tx
            for (c, w), v in zip(cols, vals):
                if c == "المنتج":
                    sv.ar(xx + w - 1.5, yy + 4.4, v, 2.4, MAUVE, "right", 600)
                else:
                    sv.text(xx + 1.5, yy + 4.3, v, 2.2, INK, weight=700 if c == "TIER" else 500)
                xx += w
            yy += ROW_H
            row += 1
        sv.line(tx, yy, tx + 450, yy, MAUVE, 0.25)
    sv.rect(tx, ty + 6, 450, yy - ty - 6, "none", INK, 0.3)
    sv.text(tx, yy + 5, "Product sizes measured from the KARA Duo design (scaled to its 112 × 248 cm stand). * Box = product + 5 mm; confirm with one real carton per SKU. Facings = across row1+row2 / deep.", 2.1, "#6B6070")
    # ---- notes
    ny = yy + 14
    sv.text(tx, ny, "DESIGN NOTES", 3.4, INK, weight=700, ls=0.3)
    sv.ar(tx + 450, ny, "ملاحظات التصميم", 3.6, MAUVE, "right", 700)
    sv.line(tx, ny + 1.6, tx + 450, ny + 1.6, INK, 0.3)
    notes = NOTES
    for i, n in enumerate(notes):
        sv.ar(tx + 450, ny + 7.5 + i * 5.6, "•  " + n, 2.55, INK, "right", 500)
    # ---- needed from client
    qy = ny + 7.5 + len(notes) * 5.6 + 6
    sv.rect(tx, qy, 450, 64, "#FDF2F7", PINK, 0.35, rx=2)
    sv.text(tx + 4, qy + 7, "REQUIRED FROM KARA Duo BEFORE PRODUCTION", 3.0, PINK, weight=700, ls=0.2)
    sv.ar(tx + 446, qy + 7, "مطلوب قبل التنفيذ", 3.4, PINK, "right", 700)
    req = REQ
    for i, r in enumerate(req):
        sv.ar(tx + 446, qy + 14.5 + i * 6.0, r, 2.6, INK, "right", 600)
    # ---- F: CNC tester tray plans
    fy = qy + 72
    view_title(sv, tx + 2, fy, "F", "TESTER TRAY — CNC CUT PLAN (developed)", "مخطط تفريز صواني التستر", "SCALE 1:5 — 12 mm solid surface, front 22 mm = UV-printed name band")
    k3 = 2.0
    draw_tray_plan(sv, tx + 14, fy + 62, k3, TIERS[TRAY_TIERS[0]])
    sv.text(tx + 4, fy + 62 - 14, TIERS[TRAY_TIERS[0]][0], 3.2, MAUVE, weight=700)
    draw_tray_plan(sv, tx + 14, fy + 114, k3, TIERS[TRAY_TIERS[1]])
    sv.text(tx + 4, fy + 114 - 14, TIERS[TRAY_TIERS[1]][0], 3.2, MAUVE, weight=700)
    sv.text(tx + 14, fy + 121, "Other tiers follow the same rule: cup centre at 62 % of tray length, testers centred in bay, cups spaced evenly; diameters per schedule.", 2.1, "#6B6070")
    return wrap("".join(sv.e))


# ================================================================= output
def main():
    sheets = SHEETS() if SHEETS else [("sheet01_GA", sheet1()), ("sheet02_planogram", sheet2())]
    paths = []
    for n, s in ((f"{PREFIX}_{nm}.svg", sv_) for nm, sv_ in sheets):
        p = os.path.join(OUT, n)
        open(p, "w", encoding="utf-8").write(s)
        paths.append(p)
    html = ("<!doctype html><html><head><meta charset='utf-8'><style>@page{size:841mm 594mm;margin:0}"
            "html,body{margin:0;padding:0}.pg{width:841mm;height:594mm;page-break-after:always;overflow:hidden}"
            ".pg svg{display:block}</style></head><body>"
            + "".join(f"<div class='pg'>{s[s.index('<svg'):]}</div>" for _, s in sheets) + "</body></html>")
    hp = os.path.join(OUT, "_print.html")
    open(hp, "w", encoding="utf-8").write(html)
    js = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render.cjs")
    subprocess.run(["node", js, hp, OUT, PREFIX], check=True)
    os.remove(hp)
    print("\n".join(paths))


if __name__ == "__main__":
    main()
