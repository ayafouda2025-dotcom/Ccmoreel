#!/usr/bin/env python3
"""KARA Duo — wooden display stand built from the client file STEND WOOD-150X50CM.

Uses the six die-cut trays exactly as drawn in the client PDF (1:1, 504-505 x 300 mm,
cut-outs extracted to assets_d/trays.json by extract_trays.py) and the stand shape of
the approved render (cabinet, header with logo on top, 6 shelves).

Applied requests: only the tester rail is slanted (20 deg), boxed stock stands upright
in the die-cut pockets behind it, campaign prints on each shelf back, premium finish.

    python3 display-stand/src/build_d.py
"""
import base64, collections, json, math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402
from build import (f, Svg, IVORY, LAV, LAV_L, LAV_XL, LAV_D, MAUVE, PINK, PINK_L, GOLD, GOLD_D, GOLD_L,  # noqa: E402
                   INK, LINE, DIM, dim_h, dim_v, view_title, bubble, leader, fmt)

ROOT = B.ROOT
ASSETS = os.path.join(ROOT, "assets_d")
TRAYS = json.load(open(os.path.join(ASSETS, "trays.json")))

# ---------------------------------------------------------------- geometry (cm)
TRAY_W, TRAY_D = 50.5, 30.0          # client trays (504-505 x 300 mm)
BEVEL_D, BEVEL_H = 2.4, 1.8          # 30 mm chamfered front edge of the 18 mm shelf (file: "3cm")
SIDE = 1.8                            # side panels MDF 18 mm
IW = 50.8                             # internal width = tray + 1.5 mm clearance each side
W = IW + 2 * SIDE                     # 54.4 outer width
SHELF_D = BEVEL_D + TRAY_D            # 32.4
PRINT_T, BACK_T = 0.6, 1.8            # back print panel (6 mm forex) + back MDF 18 mm
D = SHELF_D + 0.2 + PRINT_T + BACK_T  # 35.0
H = 150.0
PLINTH = 6.1
NT = 6
PITCH = 20.65
TIER_Z = [PLINTH + PITCH * i for i in range(NT)]   # shelf board underside
TOP_Z = PLINTH + PITCH * NT                          # 130.0
HEADER = H - TOP_Z                                   # 20.0
BT, PLATE = 1.8, 1.2                 # shelf board + 12 mm die-cut pocket plate
RAMP_ANG = 20.0
CLEAR = PITCH - BT - PLATE           # 17.65 product clearance
OFF = (IW - TRAY_W) / 2              # tray offset inside cabinet

# shelf order, bottom -> top  (file tray number)
ORDER = [2, 3, 1, 4, 5, 6]
NAMES = {
    1: ("Face Highlighter · Stay Blushin'", "هايلايتر الوجه · ستاي بلاشن", "#F3C9CB", 8.5, 7.0),
    2: ("Setting Spray · Face Primer · Star Crossed Dreams", "بخاخ تثبيت · برايمر · ستار كروسد دريمز", "#E7D3EA", 15.0, 13.5),
    3: ("Highlighter Star Neon · Body Glow Brush · Star Crossed Radiance · Micro Brow Pencil",
        "هايلايتر ستار نيون · فرشاة بودي جلو · ستار كروسد ريديانس · قلم حواجب مايكرو", "#F4CDB9", 14.0, 12.5),
    4: ("Rad Rouge Lip Tint · Blissful Liquid Blush", "تنت راد روج · بلاشر سائل بليسفل", "#EBA7B9", 11.0, 10.0),
    5: ("Brow Liquid Eyeliner · Liquid Eyeliner Black · Mega Vibe Mascara · Hello Highlight · Liquid Gloss Vibe Out",
        "آيلاينر حواجب · آيلاينر أسود · ماسكارا ميقا فايب · هالو هايلايت · قلوس فايب أوت", "#DCC6B8", 14.0, 13.0),
    6: ("First Impressions Eyebrow Gel · Eyeshadow Palettes", "جل حواجب فيرست إمبريشنز · باليتات الظلال", "#3B3035", 13.0, 12.0),
}
TRAY = {t["id"]: t for t in TRAYS}
for t in TRAYS:
    thr = 40.0 if t["id"] == 6 else t["tester_row_gap_mm"] + 6.0
    for c in t["cuts"]:
        c["tester"] = c["front_gap"] <= thr
    stock = [c for c in t["cuts"] if not c["tester"]]
    first = min(c["front_gap"] for c in stock)
    t["ramp"] = max(3.0, min(7.0, first / 10 - 0.4))      # tester rail depth (cm, horizontal)


def fillcol(t, c):
    fc = tuple(c["fill"])
    if fc == (1.0, 0.95, 0.0):
        return "#F4D35E"
    if fc == (1.0, 1.0, 1.0):
        return "#FBF7F2" if t["id"] != 6 else "#F2E6D6"
    return NAMES[t["id"]][2]


def stock_h(t, c):
    if t["id"] == 6:
        return {164: 13.0, 133: 11.0, 82: 9.0}.get(int(round(c["w"])), 11.0)
    return NAMES[t["id"]][3]


def lying(c):
    return c["w"] / max(c["h"], 1) >= 1.45 or c["w"] >= 50


# ---------------------------------------------------------------- brand defs
_orig_defs = B.defs


def defs_d():
    extra = f'''
<linearGradient id="gLav" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C4A6D3"/><stop offset=".5" stop-color="#D9C3E3"/><stop offset="1" stop-color="#C4A6D3"/></linearGradient>
<linearGradient id="gLavV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCC8E6"/><stop offset="1" stop-color="#CBB0D8"/></linearGradient>
<linearGradient id="gBackD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4EEF7"/><stop offset="1" stop-color="#E5D7EC"/></linearGradient>
<linearGradient id="gBevel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EDE6EA"/></linearGradient>
'''
    return _orig_defs().replace("</defs>", extra + "</defs>")


B.defs = defs_d
_IMG = {}


def img_href(name):
    if name not in _IMG:
        data = open(os.path.join(ASSETS, name), "rb").read()
        mime = "image/png" if name.endswith(".png") else "image/jpeg"
        _IMG[name] = f"data:{mime};base64," + base64.b64encode(data).decode()
    return _IMG[name]


# ---------------------------------------------------------------- one shelf, front view
def shelf_front(sv, ox, oy, k, z0, tray_id, labels=True, banners=True):
    """ox = paper x of internal left; Z(z) = oy - z*k."""
    t = TRAY[tray_id]
    Z = lambda z: oy - z * k
    X = lambda x: ox + x * k
    ztop = z0 + PITCH                       # underside of the board above
    deck = z0 + BT + PLATE                  # product base (pocket floor ~ z0+BT, use plate top for boxes)
    # back panel + campaign prints (top-aligned under the board above)
    sv.rect(X(0), Z(ztop), IW * k, (ztop - z0 - BT) * k, "url(#gBackD)")
    if banners and t["images"]:
        cid = f"cpb{tray_id}_{int(ox)}_{int(oy)}"
        sv.add(f'<clipPath id="{cid}"><rect x="{f(X(0))}" y="{f(Z(ztop))}" width="{f(IW * k)}" height="{f((ztop - deck) * k)}"/></clipPath><g clip-path="url(#{cid})">')
        top = min(i["y"] for i in t["images"])
        for im in t["images"]:
            x = OFF + im["x"] / 10
            zt = ztop - 0.35 - (im["y"] - top) / 10
            sv.add(f'<image href="{img_href(im["file"])}" x="{f(X(x))}" y="{f(Z(zt))}" width="{f(im["w"] / 10 * k)}" '
                   f'height="{f(im["h"] / 10 * k)}" preserveAspectRatio="none"/>')
        sv.add("</g>")
    sv.rect(X(0), Z(ztop), IW * k, 6 * k, "url(#gWash)")
    # stock: front-most box of every column, upright
    cols = collections.OrderedDict()
    for c in sorted([c for c in t["cuts"] if not c["tester"]], key=lambda c: -c["front_gap"]):
        cols[(round(c["x"] / 2), round(c["w"]))] = c       # keeps the front-most per column
    for c in sorted(cols.values(), key=lambda c: -c["front_gap"]):
        x0 = OFF + c["x"] / 10
        w = c["w"] / 10
        h = min(stock_h(t, c), CLEAR - 0.3)
        B.draw_box(sv, X(x0), Z(deck), w * k, h * k, fillcol(t, c), k, label=w > 1.6)
    # tester rail (20 deg) front band
    rise = t["ramp"] * math.tan(math.radians(RAMP_ANG))
    sv.rect(X(0), Z(z0 + BT + PLATE + rise), IW * k, (PLATE + rise) * k, "url(#gTray)", "#00000025", 0.08)
    yb = Z(z0 + BT + PLATE + rise * 0.55)
    for c in [c for c in t["cuts"] if c["tester"]]:
        cx = X(OFF + (c["x"] + c["w"] / 2) / 10)
        w = c["w"] / 10
        col = fillcol(t, c)
        if lying(c):
            sv.rect(cx - w / 2 * k, yb - 1.2 * k, w * k, 1.2 * k, col, "#00000045", 0.08, rx=0.2 * k)
            sv.rect(cx - w / 2 * k, yb - 1.2 * k, w * k, 0.3 * k, "#FFFFFF66")
        else:
            th = NAMES[tray_id][4]
            sv.ellipse(cx, yb, (w / 2 + 0.35) * k, 0.4 * k, GOLD)
            sv.rect(cx - w / 2 * k, yb - th * 0.62 * k, w * k, th * 0.62 * k, col, "#00000045", 0.08, rx=w * 0.15 * k)
            sv.rect(cx - w / 2 * k, yb - th * k, w * k, th * 0.38 * k, "#FFFFFF" if col != "#FBF7F2" else MAUVE, "#00000045", 0.08, rx=w * 0.2 * k)
            sv.rect(cx - w / 2 * k + w * 0.15 * k, yb - th * k + 0.2, w * 0.15 * k, th * k - 0.4, "#FFFFFF66")
            if w >= 1.8:
                sv.rect(cx - w / 2 * k, yb - th * 0.55 * k, w * k, 0.9 * k, "url(#gGold)")
    # shelf board with 30 mm bevel strip (printed names + TESTER)
    sv.rect(X(0), Z(z0 + BT), IW * k, BT * k, "url(#gBevel)", "#00000030", 0.08)
    sv.rect(X(0), Z(z0 + BT), IW * k, 0.18 * k, "url(#gGoldV)")
    if labels:
        en, ar = NAMES[tray_id][0], NAMES[tray_id][1]
        sv.text(X(IW * 0.27), Z(z0 + 0.62), "TESTER · عينة تجربة", 0.55 * k, MAUVE, "middle", "cairo", 700)
        sv.text(X(IW * 0.66), Z(z0 + 1.05), en.upper()[:70], 0.36 * k, INK, "middle", weight=700, ls=0.03 * k)
        sv.ar(X(IW * 0.66), Z(z0 + 0.3), ar, 0.42 * k, MAUVE, "middle", 700)
    sv.rect(X(0), Z(z0), IW * k, 0.5 * k, "#FFF6D8", None, extra='opacity=".9"')     # LED glow line


# ---------------------------------------------------------------- full front elevation
def front_elevation(sv, ox, oy, k):
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    sv.ellipse(X(W / 2), Z(0) + 0.5, W * k * 0.58, 1.4, "#00000016")
    for i, z0 in enumerate(TIER_Z):
        shelf_front(sv, X(SIDE), oy, k, z0, ORDER[i], labels=True)
    # top board under header
    sv.rect(X(SIDE), Z(TOP_Z + BT), IW * k, BT * k, "url(#gLavV)")
    sv.rect(X(SIDE), Z(TOP_Z), IW * k, 0.5 * k, "#FFF6D8")
    # header (same shape as the approved render: flush panel with logo + slogan)
    sv.rect(X(0), Z(H), W * k, (H - TOP_Z - BT) * k, "url(#gLavV)")
    sv.rect(X(0), Z(H), W * k, 0.4 * k, "url(#gGoldV)")
    B.logo(sv, X(W / 2), Z(TOP_Z + BT + 10.6), 4.6 * k, MAUVE)
    sv.ar(X(W / 2), Z(TOP_Z + BT + 3.6), "صُنع ليعتني بجمالك", 2.5 * k, MAUVE, "middle", 700)
    # side panels with champagne edge
    for x0 in (0, W - SIDE):
        sv.rect(X(x0), Z(TOP_Z + BT), SIDE * k, (TOP_Z + BT - PLINTH) * k, "url(#gLav)")
        sv.rect(X(x0 + (SIDE - 0.25 if x0 == 0 else 0)), Z(H), 0.25 * k, (H - PLINTH) * k, "url(#gGoldV)")
    # plinth (recessed 20 mm) + champagne kick
    sv.rect(X(1.0), Z(PLINTH), (W - 2) * k, PLINTH * k, "#B596C4")
    sv.rect(X(1.0), Z(PLINTH), (W - 2) * k, 0.3 * k, "url(#gGoldV)")
    sv.rect(X(0), Z(H), W * k, (H - PLINTH) * k, "none", LINE, 0.3)
    sv.line(X(-6), Z(0), X(W + 6), Z(0), LINE, 0.35)


# ---------------------------------------------------------------- side section A-A
def section(sv, ox, oy, k):
    Y = lambda y: ox + y * k
    Z = lambda z: oy - z * k
    sv.rect(Y(0), Z(H), D * k, (H - PLINTH) * k, "#F6F1F8")
    yb0 = SHELF_D + 0.2
    sv.rect(Y(yb0), Z(TOP_Z), PRINT_T * k, (TOP_Z - PLINTH - BT) * k, "url(#hAcr)", LAV_D, 0.15)
    sv.rect(Y(yb0 + PRINT_T), Z(H), BACK_T * k, (H - PLINTH) * k, "url(#hMDF)", LINE, 0.25)
    for i, z0 in enumerate(TIER_Z):
        t = TRAY[ORDER[i]]
        # board with bevel
        sv.poly([(Y(BEVEL_D), Z(z0 + BT)), (Y(SHELF_D), Z(z0 + BT)), (Y(SHELF_D), Z(z0)), (Y(0), Z(z0))], "url(#hMDF)", LINE, 0.25)
        sv.poly([(Y(0), Z(z0)), (Y(BEVEL_D), Z(z0 + BT)), (Y(BEVEL_D), Z(z0))], "url(#gBevel)", LINE, 0.2)
        # die-cut pocket plate behind the rail
        r = t["ramp"]
        sv.rect(Y(BEVEL_D + r), Z(z0 + BT + PLATE), (SHELF_D - BEVEL_D - r) * k, PLATE * k, "url(#hSolid)", LINE, 0.2)
        # tester rail 20 deg
        rise = r * math.tan(math.radians(RAMP_ANG))
        sv.poly([(Y(BEVEL_D), Z(z0 + BT)), (Y(BEVEL_D), Z(z0 + BT + PLATE * 0.6)), (Y(BEVEL_D + r), Z(z0 + BT + PLATE + rise)),
                 (Y(BEVEL_D + r), Z(z0 + BT))], "#FFFFFF", LINE, 0.22)
        # LED
        sv.rect(Y(BEVEL_D + 0.5), Z(z0), 1.2 * k, 0.7 * k, "#FFF6D8", LINE, 0.12)
        # sample stock (dashed)
        h = min(NAMES[t["id"]][3], CLEAR - 0.3)
        sv.rect(Y(BEVEL_D + r + 0.5), Z(z0 + BT + h), (SHELF_D - BEVEL_D - r - 1.0) * k, h * k, "none", PINK, 0.2, extra='stroke-dasharray="1.2 .7"')
        th = NAMES[t["id"]][4]
        sv.rect(Y(BEVEL_D + r * 0.5 - 0.8), Z(z0 + BT + PLATE + rise * 0.5 + th), 1.6 * k, th * k, "none", MAUVE, 0.2, extra='stroke-dasharray="1 .6"')
        sv.text(Y(-2), Z(z0 + PITCH / 2), f"S{i + 1}", 2.4, MAUVE, "end", weight=700)
    # top board + header box
    sv.rect(Y(0), Z(TOP_Z + BT), SHELF_D * k, BT * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(0), Z(H), BT * k, (H - TOP_Z - BT) * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(0), Z(H), (D - BACK_T) * k, BT * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(10), Z(TOP_Z + 9), 10 * k, 3 * k, "#DDD", LINE, 0.15)
    sv.text(Y(15), Z(TOP_Z + 9) - 0.8, "24V DRIVER", 1.6, INK, "middle", weight=600)
    # plinth + feet
    sv.rect(Y(2), Z(PLINTH), (D - 4) * k, (PLINTH - 1.5) * k, "#B596C4", LINE, 0.2)
    for y in (4, D - 4):
        sv.rect(Y(y - 0.8), Z(1.5), 1.6 * k, 1.5 * k, "#888", LINE, 0.12)
    sv.rect(Y(0), Z(H), D * k, (H - PLINTH) * k, "none", LINE, 0.35)
    sv.line(Y(-6), Z(0), Y(D + 6), Z(0), LINE, 0.35)


# ---------------------------------------------------------------- tray CNC plan
def tray_plan(sv, ox, oy, k, tray_id, title):
    """ox,oy = paper position of the tray's back-left corner; plan drawn with front at the bottom."""
    t = TRAY[tray_id]
    tw, td = t["w"] / 10, t["h"] / 10
    s = k / 10                                # paper mm per file mm
    X = lambda x: ox + x * k
    Yd = lambda y: oy + y * k                 # y = distance from back edge (cm)
    sv.rect(X(0), Yd(0), tw * k, td * k, "#6F5790", LINE, 0.3)
    # bevel (trapezoid, as file)
    sv.poly([(X(0), Yd(td)), (X(tw), Yd(td)), (X(tw - BEVEL_D * 0.45), Yd(td + BEVEL_D)), (X(BEVEL_D * 0.45), Yd(td + BEVEL_D))],
            "#FFFFFF", LINE, 0.25)
    # tester rail zone
    sv.rect(X(0), Yd(td - t["ramp"]), tw * k, t["ramp"] * k, "url(#hAcr)", None)
    sv.line(X(0), Yd(td - t["ramp"]), X(tw), Yd(td - t["ramp"]), GOLD_D, 0.3, "2 1")
    sv.add(f'<g transform="translate({f(ox)} {f(oy)}) scale({f(s)})">')
    for c in t["cuts"]:
        fill = "#F6AAAD" if not c["tester"] else "#FFFFFF"
        if tuple(c["fill"]) == (1.0, 0.95, 0.0) and not c["tester"]:
            fill = "#FFF24D"
        if tuple(c["fill"]) == (1.0, 1.0, 1.0) and not c["tester"]:
            fill = "#FFFFFF"
        sv.path(c["d"], fill, GOLD_D if c["tester"] else "#00000040", (0.6 if c["tester"] else 0.25) / s * 0.1)
    sv.add("</g>")
    # dims
    dim_h(sv, X(0), X(tw), Yd(0) - 5, Yd(0), fmt(tw), size=2.3)
    dim_v(sv, Yd(0), Yd(td), X(tw) + 6, X(tw), fmt(td), size=2.2, left=False)
    dim_v(sv, Yd(td), Yd(td + BEVEL_D), X(tw) + 6, X(tw), fmt(BEVEL_D), size=1.9, left=False)
    dim_v(sv, Yd(td - t["ramp"]), Yd(td), X(0) - 5, X(0), fmt(t["ramp"]), size=1.9)
    gap = t["tester_row_gap_mm"] / 10
    dim_v(sv, Yd(td - gap), Yd(td), X(tw) + 13, X(tw), fmt(gap), size=1.9, left=False)
    sv.text(ox, oy - 11, title, 3.0, INK, weight=700)
    sv.text(ox, oy + (td + BEVEL_D) * k + 4.5, NAMES[tray_id][0][:95], 1.9, INK, weight=600)
    sv.ar(ox + tw * k, oy + (td + BEVEL_D) * k + 8.3, NAMES[tray_id][1], 2.1, MAUVE, "right", 700)
    cnt = collections.Counter((int(round(c["w"])), int(round(c["h"])), "T" if c["tester"] else "S") for c in t["cuts"])
    parts = [f"{w}×{h}{'T' if ty == 'T' else ''} ×{n}" for (w, h, ty), n in sorted(cnt.items(), key=lambda kv: (kv[0][2], -kv[1]))]
    line, yy = "", oy + (td + BEVEL_D) * k + 12.0
    for p in parts:
        if len(line) + len(p) > 88:
            sv.text(ox, yy, line, 1.7, "#5E5466")
            line, yy = "", yy + 2.6
        line += ("   " if line else "CUT LIST (mm): ") + p
    if line:
        sv.text(ox, yy, line, 1.7, "#5E5466")


# ---------------------------------------------------------------- sheets
SPECS = [
    ("Overall", "الأبعاد الكلية", f"{fmt(W)} W × {fmt(D)} D × {fmt(H)} H cm"),
    ("Trays", "الصواني", "6 × 50.5 × 30 cm — client file 1:1"),
    ("Shelf pitch", "المسافة بين الأرفف", f"{fmt(PITCH)} cm · product clear {fmt(CLEAR)} cm"),
    ("Testers / stock", "التستر / المخزون", "tester rail 20° · boxes upright in pockets"),
    ("Front edge", "حافة الرف", "30 mm bevel (file '3cm') — printed names"),
    ("Header", "الهيدر", f"{fmt(HEADER)} cm · logo + slogan (as render)"),
    ("Lighting", "الإضاءة", "24 V LED 4000 K under each shelf ≈ 40 W"),
    ("Est. weight", "الوزن التقريبي", "≈ 45 kg empty"),
]
LEGEND_D = [
    ("Carcass: MDF 18 mm, satin PU lacquer Lavender #D0B9D9, champagne edge strip", "الهيكل MDF ١٨مم دهان ساتان لافندر + شريط شامبين"),
    ("Shelf: MDF 18 mm, front edge bevelled 30 mm (24 × 18), white lacquer + UV print", "الرف MDF ١٨مم بحافة مشطوفة ٣سم مطبوع عليها الأسماء"),
    ("Pocket plate: 12 mm MDF / PVC, die-cut per client file, lacquer Mauve", "لوح الجيوب ١٢مم مفرّغ حسب ملف العميل"),
    ("Tester rail: 12 mm solid surface at 20°, CNC holes per file tester row", "مسطرة التستر مائلة ٢٠° بفتحات حسب الملف"),
    ("Tester rings: 3 mm champagne mirror acrylic + magnet / anti-theft cable", "حلقات تستر شامبين + مغناطيس/سلك حماية"),
    ("LED: 24 V, 4000 K, CRI ≥ 95, aluminium profile under each shelf", "إضاءة LED تحت كل رف"),
    ("Back prints: 6 mm forex, UV print of the campaign images in the file", "طباعة صور الحملة على فوركس ٦مم خلف كل رف"),
    ("Back: MDF 18 mm; plinth recessed 10 mm + levelling feet", "ظهر MDF ١٨مم وقاعدة بأرجل تسوية"),
    ("Header: MDF 18 mm lavender, raised 5 mm acrylic logo (mauve)", "هيدر لافندر بشعار أكريليك بارز"),
]


def specs_box(sv, x, y, w):
    sv.text(x, y, "KEY SPECIFICATIONS", 3.4, INK, weight=700, ls=0.3)
    sv.ar(x + w, y, "المواصفات الأساسية", 3.6, MAUVE, "right", 700)
    sv.line(x, y + 1.6, x + w, y + 1.6, INK, 0.3)
    for i, (en, ar, v) in enumerate(SPECS):
        yy = y + 4 + i * 6.2
        sv.rect(x, yy, w, 6.2, "#FFFFFF" if i % 2 else LAV_XL)
        sv.text(x + 2, yy + 4.2, en.upper(), 2.0, "#6B6070", weight=700, ls=0.2)
        sv.text(x + 46, yy + 4.3, v, 2.55, INK, weight=600)
        sv.ar(x + w - 2, yy + 4.3, ar, 2.4, MAUVE, "right", 700)


def legend(sv, lx, ly, wdt):
    sv.text(lx, ly, "MATERIALS & FINISHES", 3.4, INK, weight=700, ls=0.3)
    sv.ar(lx + wdt, ly, "الخامات والتشطيبات", 3.6, MAUVE, "right", 700)
    sv.line(lx, ly + 1.6, lx + wdt, ly + 1.6, INK, 0.3)
    for i, (en, ar) in enumerate(LEGEND_D):
        yy = ly + 7 + i * 5.3
        bubble(sv, lx + 2.2, yy - 1.0, i + 1, 2.0)
        sv.text(lx + 6, yy, en, 2.1, INK)
        sv.ar(lx + wdt, yy, ar, 2.2, MAUVE, "right", 600)


def sheet1():
    sv = Svg()
    B.frame(sv, 1, "General Arrangement — Front Elevation & Section", "المخطط العام — الواجهة والقطاع", "1:3 / 1:2 @A1")
    k = 10 / 3                                # 1:3
    ox, oy = 92.0, 556.0
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    front_elevation(sv, ox, oy, k)
    view_title(sv, 40, 30, "A", "FRONT ELEVATION", "الواجهة الأمامية", "SCALE 1:3")
    dim_h(sv, X(0), X(W), Z(H) - 11, Z(H), fmt(W))
    dim_h(sv, X(SIDE), X(W - SIDE), Z(H) - 5, Z(H), fmt(IW) + " internal")
    dim_h(sv, X(0), X(SIDE), Z(0) + 8, Z(0), fmt(SIDE), size=2.1, above=False)
    chain = [0, PLINTH] + TIER_Z[1:] + [TOP_Z, H]
    xr = X(W) + 10
    for a, b_ in zip(chain[:-1], chain[1:]):
        dim_v(sv, Z(a), Z(b_), xr, X(W), fmt(b_ - a), left=False)
    dim_v(sv, Z(0), Z(H), X(W) + 22, X(W), fmt(H), left=False)
    for i, z0 in enumerate(TIER_Z):
        zc = Z(z0 + PITCH / 2)
        sv.rect(X(0) - 19, zc - 3.2, 13, 6.4, MAUVE, rx=1)
        sv.text(X(0) - 12.5, zc + 1.1, f"S{i + 1}", 3.0, "#fff", "middle", weight=700)
        sv.text(X(0) - 12.5, zc + 6.3, f"tray {ORDER[i]}", 2.0, DIM, "middle", weight=600)
        sv.text(X(0) - 12.5, zc + 9.0, f"+{fmt(z0 + BT)}", 1.9, DIM, "middle")

    sx = 330.0
    section(sv, sx, oy, k)
    view_title(sv, 300, 30, "B", "SECTION A–A", "قطاع جانبي", "SCALE 1:3")
    Y = lambda y: sx + y * k
    dim_h(sv, Y(0), Y(D), Z(H) - 11, Z(H), fmt(D))
    dim_v(sv, Z(0), Z(H), Y(D) + 18, Y(D), fmt(H), left=False)
    for a, b_ in ((0, PLINTH), (TOP_Z, H)):
        dim_v(sv, Z(a), Z(b_), Y(D) + 9, Y(D), fmt(b_ - a), left=False)
    pts = [0, BEVEL_D, SHELF_D, D]
    for a, b_ in zip(pts[:-1], pts[1:]):
        dim_h(sv, Y(a), Y(b_), Z(0) + 9, Z(0), fmt(b_ - a), size=2.2, above=False)

    # detail: one shelf 1:2
    k2 = 5.0
    dx, dy = 560.0, 205.0
    view_title(sv, 520, 30, "C", "DETAIL — SHELF S1 (TRAY 2)", "تفصيلة الرف", "SCALE 1:2")
    Yd = lambda y: dx + y * k2
    Zd = lambda z: dy - z * k2
    z0 = TIER_Z[0]
    sv.add(f'<clipPath id="cpD"><rect x="{f(Yd(-6))}" y="{f(Zd(z0 + PITCH + 2.5))}" width="{f((D + 10) * k2)}" height="{f((PITCH + 5) * k2)}"/></clipPath>'
           f'<g clip-path="url(#cpD)"><g transform="translate({f(dx - sx * k2 / k)} {f(dy - oy * k2 / k)}) scale({f(k2 / k)})">')
    section(sv, sx, oy, k)
    sv.add("</g></g>")
    zb = Zd(z0 - 2.5)
    for zz in (z0 + PITCH + 2.5, z0 - 2.5):
        sv.path(f"M{f(Yd(-2))},{f(Zd(zz))} L{f(Yd(14))},{f(Zd(zz))} l1.5,-2 l2,4 l1.5,-2 L{f(Yd(D + 2))},{f(Zd(zz))}", "none", INK, 0.2)
    t = TRAY[ORDER[0]]
    pts = [0, BEVEL_D, BEVEL_D + t["ramp"], SHELF_D, SHELF_D + 0.2 + PRINT_T, D]
    for a, b_ in zip(pts[:-1], pts[1:]):
        dim_h(sv, Yd(a), Yd(b_), zb + 7, zb, fmt(b_ - a), size=2.1, above=(b_ - a) > 2)
    dim_h(sv, Yd(0), Yd(D), zb + 14, None, fmt(D), size=2.3)
    xr = Yd(D) + 8
    for a, b_ in ((z0, z0 + BT), (z0 + BT, z0 + BT + PLATE), (z0 + BT + PLATE, z0 + PITCH)):
        dim_v(sv, Zd(a), Zd(b_), xr, Yd(D), fmt(b_ - a), size=2.0, left=False)
    dim_v(sv, Zd(z0), Zd(z0 + PITCH), xr + 9, Yd(D), fmt(PITCH), size=2.1, left=False)
    rise = t["ramp"] * math.tan(math.radians(RAMP_ANG))
    cxp, czp = Yd(BEVEL_D), Zd(z0 + BT + PLATE * 0.6)
    sv.text(Yd(BEVEL_D + t["ramp"]) + 2, Zd(z0 + BT + PLATE + rise) - 1.5, "20°", 2.8, DIM, weight=700)
    sv.text(Yd(BEVEL_D + 3), Zd(z0 + 15), "TESTER", 2.2, MAUVE, weight=700)
    sv.text(Yd(18), Zd(z0 + 16.2), "STOCK — boxed, upright in pockets", 2.1, PINK, "middle", weight=700)
    sv.ar(Yd(18), Zd(z0 + 18.6), "المخزون بالكرتون واقف داخل الجيوب", 2.3, PINK, "middle", 700)
    for (a, b_, n) in [((Yd(1.0), Zd(z0 + 0.8)), (Yd(-4), Zd(z0 + 6)), 2), ((Yd(20), Zd(z0 + BT + PLATE * 0.5)), (Yd(22), Zd(z0 - 4)), 3),
                       ((Yd(BEVEL_D + 1.5), Zd(z0 + BT + PLATE * 0.6)), (Yd(-4), Zd(z0 + 11)), 4),
                       ((Yd(BEVEL_D + 1.1), Zd(z0 + 0.35)), (Yd(8), Zd(z0 - 4)), 6),
                       ((Yd(SHELF_D + 0.5), Zd(z0 + 12)), (Yd(D) + 3, Zd(z0 + 20)), 7), ((Yd(D - 0.9), Zd(z0 + 6)), (Yd(D) + 3, Zd(z0 + 4)), 8)]:
        leader(sv, a[0], a[1], b_[0], b_[1], n)

    specs_box(sv, 520, 262, 300)
    legend(sv, 520, 330, 300)
    sv.text(520, 392, "NOTES", 3.2, INK, weight=700, ls=0.3)
    sv.ar(820, 392, "ملاحظات", 3.4, MAUVE, "right", 700)
    sv.line(520, 393.6, 820, 393.6, INK, 0.3)
    notes = [
        "الصواني الست مأخوذة من ملف العميل بمقاسها الحقيقي ١:١ (٥٠٫٥ × ٣٠ سم) وكل فتحة في مكانها ومقاسها بالظبط.",
        f"العرض الداخلي {fmt(IW)} سم (الصينية + ١٫٥ مم خلوص لكل جنب)، فالعرض الخارجي {fmt(W)} سم بجوانب ١٨ مم.",
        "التستر بس على مسطرة مائلة ٢٠° في الصف الأمامي، والكراتين واقفة مستقيمة في جيوبها ورا.",
        "حافة الرف المشطوفة ٣ سم (زي الملف) عليها اسم المنتج وكلمة «عينة تجربة»، وصور الحملة خلف كل رف.",
        f"أقصى ارتفاع للمنتج {fmt(CLEAR)} سم — ارتفاعات المنتجات في الواجهة تقديرية للعرض فقط.",
        "ترتيب الأرفف من تحت لفوق: صينية ٢، ٣، ١، ٤، ٥، ٦ (الباليتات فوق زي الصورة) — يتغير بسهولة.",
    ]
    for i, n in enumerate(notes):
        sv.ar(820, 400 + i * 5.2, "•  " + n, 2.3, INK, "right", 500)
    return B.wrap("".join(sv.e))


def sheet2():
    sv = Svg()
    B.frame(sv, 2, "Die-cut Tray Plans — CNC (from client file, 1:1 data)", "مخططات تفريز الصواني — من ملف العميل", "1:2.5 @A1")
    k = 4.0
    pos = [(40, 70), (300, 70), (560, 70), (40, 300), (300, 300)]
    view_title(sv, 40, 30, "D", "TRAY PLANS — FRONT AT BOTTOM", "مساقط الصواني — الواجهة تحت", "SCALE 1:2.5 — pink = stock pockets · white/gold = tester holes on the 20° rail")
    for i in range(5):
        tid = ORDER[::-1][i]
        s_no = ORDER.index(tid) + 1
        tray_plan(sv, pos[i][0], pos[i][1], k, tid, f"S{s_no} — TRAY {tid}")
    # last tray in the free slot, title block below
    tid = ORDER[0]
    tray_plan(sv, 560, 300, k, tid, f"S1 — TRAY {tid}")
    sv.text(40, 488, "• Pocket depth 12 mm through the pocket plate; tester holes cut through the 12 mm rail. All cut-outs = client file STEND WOOD-150X50CM (CorelDRAW), 1:1.", 2.2, INK)
    sv.text(40, 493.5, "• Tester row distance from the front edge per file: tray1 20 · tray2 17.4 · tray3 19.5 · tray4 20 · tray5 17.5 · tray6 10.3–34 mm.", 2.2, INK)
    sv.ar(520, 501, "• الأبعاد والفتحات منقولة من ملف العميل بالملي — المسطرة الأمامية المائلة (مظلّلة) هي مكان التستر.", 2.4, MAUVE, "right", 600)
    return B.wrap("".join(sv.e))


def sheet3():
    sv = Svg()
    B.frame(sv, 3, "Shelf Elevations & Campaign Prints", "واجهة كل رف وصور الحملة", "1:2.5 @A1")
    k = 4.0
    view_title(sv, 40, 30, "E", "SHELF-BY-SHELF FRONT VIEWS", "واجهة كل رف بالتفصيل", "SCALE 1:2.5 — product heights indicative")
    cols = [(60, 0), (330, 1)]
    for idx in range(NT):
        i = NT - 1 - idx
        cx_, row = (60 if idx % 2 == 0 else 330), idx // 2
        ox = cx_
        top = 62 + row * 148
        z0 = TIER_Z[i]
        oy = top + (PITCH + 1.0) * k + z0 * k
        Z = lambda z: oy - z * k
        sv.rect(ox - SIDE * k, Z(z0 + PITCH + BT), SIDE * k, (PITCH + BT + 1.0) * k, "url(#gLav)")
        sv.rect(ox + IW * k, Z(z0 + PITCH + BT), SIDE * k, (PITCH + BT + 1.0) * k, "url(#gLav)")
        shelf_front(sv, ox, oy, k, z0, ORDER[i])
        sv.rect(ox, Z(z0 + PITCH + BT), IW * k, BT * k, "url(#gLavV)")
        sv.text(ox - SIDE * k, Z(z0 + PITCH + BT) - 3, f"S{i + 1}  ·  TRAY {ORDER[i]}  ·  +{fmt(z0 + BT)} cm", 3.0, MAUVE, weight=700)
        dim_h(sv, ox, ox + IW * k, Z(z0) + 7, Z(z0), fmt(IW), size=2.2, above=False)
        dim_v(sv, Z(z0), Z(z0 + PITCH), ox + IW * k + SIDE * k + 6, ox + IW * k + SIDE * k, fmt(PITCH), size=2.1, left=False)
    # print schedule
    tx, ty = 600.0, 70.0
    sv.text(tx, ty, "CAMPAIGN PRINTS", 3.4, INK, weight=700, ls=0.3)
    sv.ar(tx + 225, ty, "جدول الطباعة", 3.6, MAUVE, "right", 700)
    sv.line(tx, ty + 1.6, tx + 225, ty + 1.6, INK, 0.3)
    yy = ty + 7
    for i in range(NT - 1, -1, -1):
        t = TRAY[ORDER[i]]
        sv.text(tx, yy, f"S{i + 1} · tray {t['id']}", 2.4, MAUVE, weight=700)
        yy += 4.4
        for im in t["images"]:
            sv.text(tx + 4, yy, f"{im['file']}  —  {fmt(min(im['w'], 508) / 10)} × {fmt(im['h'] / 10)} cm  @ x {fmt(OFF + im['x'] / 10)}", 2.0, INK)
            yy += 3.6
        yy += 2.5
    sv.text(tx, yy + 3, "Print on 6 mm forex, satin laminate; top-aligned 3.5 mm under the shelf above.", 2.0, "#5E5466")
    sv.ar(tx + 225, yy + 9, "الصور مقصوصة على العرض الداخلي ٥٠٫٨ سم.", 2.2, MAUVE, "right", 600)
    return B.wrap("".join(sv.e))


B.PREFIX = "KARA-Duo_stand-wood_150x54"
B.PROJECT_EN = f"KARA Duo — Wooden Display Stand  {fmt(W)} × {fmt(D)} × {fmt(H)} cm"
B.NSHEETS = 3
B.SHEETS = lambda: [("sheet01_GA", sheet1()), ("sheet02_tray-CNC", sheet2()), ("sheet03_shelves-prints", sheet3())]

if __name__ == "__main__":
    B.main()
