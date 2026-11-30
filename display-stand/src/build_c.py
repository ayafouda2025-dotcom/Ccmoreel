#!/usr/bin/env python3
"""KARA Duo display unit — OPTION C "Khuzama Arch" (new shape).

Same envelope 112 x 49 x 248 cm and the same rules (only the tester trays are
slanted 20 deg, boxed stock stands upright behind), but a new form:
  * two CNC-fluted, lit pillars instead of flat side panels,
  * a Saudi-arch lightbox crown (apex at 248),
  * a "waterfall" profile — tiers step back from 0 cm (bottom) to 14 cm (top)
    so every tier is seen from above,
  * a full-height try-on mirror on the right side.

    python3 display-stand/src/build_c.py
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402
from build import (f, P, Svg, IVORY, LAV, LAV_L, LAV_XL, LAV_D, MAUVE, PINK, PINK_L, GOLD, GOLD_D, GOLD_L,  # noqa: E402
                   INK, LINE, DIM, dim_h, dim_v, view_title, bubble, leader, fmt)

# ---------------------------------------------------------------- geometry
W, D, H = B.W, B.D, B.H
B.SIDE = 8.0                       # fluted pillars
B.IW = W - 2 * B.SIDE              # 96 display width
B.PLINTH = 10.0
B.DRAWER_TOP = 10.0
B.PITCH = 33.0
B.TIER_Z = [B.DRAWER_TOP + B.PITCH * i for i in range(B.NT)]   # 10 .. 175
B.TOP_Z = B.DRAWER_TOP + B.PITCH * B.NT                          # 208
SIDE, IW, PITCH, TIER_Z, TOP_Z, PLINTH = B.SIDE, B.IW, B.PITCH, B.TIER_Z, B.TOP_Z, B.PLINTH
PROF_UP, PROF_DN, BT = B.PROF_UP, B.PROF_DN, B.BT
TRAY_RISE = B.TRAY_RISE
R_TOP = 14.0                       # waterfall recess at the top tier
PILLAR_TOP = 236.0
CAP_T = 2.5
CROWN_Y0, CROWN_Y1 = 15.0, 27.0    # crown lightbox depth
CROWN_SPRING = 226.0
LBOX = B.LBOX_Y0                   # 44.2 light-box face
BACK = B.BACK_Y0                   # 47.2
MIRROR = (20.5, 42.5, 95.0, 200.0)  # y0, y1, z0, z1 on the right side face


def rf(z):
    """Front-face recess (cm) of the waterfall profile at height z."""
    t = min(max((z - B.DRAWER_TOP) / (TIER_Z[-1] - B.DRAWER_TOP), 0.0), 1.0)
    return R_TOP * t ** 1.5


def stock_split(z0):
    """(deckA_y0, split_y or None, deck_end) for a tier."""
    r = rf(z0)
    a0, a1 = r + B.LIP_Y1, LBOX
    if a1 - a0 >= 18:
        return a0, a0 + (a1 - a0) / 2, a1
    return a0, None, a1


# ---------------------------------------------------------------- merchandising (bottom -> top, 96 cm)
TIERS = [
    ("T1", "المجموعات والأساس · Sets & Base", [
        P("Body Glow Collection", "مجموعة بودي جلو", 26, "kit", 1, 24.0, 22.0, "#A22D6E", "#C93E82"),
        P("Loose Powder", "بودرة سائبة", 24, "jar", 2, 11.0, 9.5, "#F2C9B8", "#E9B9A4"),
        P("Primer", "برايمر", 23, "squeeze", 3, 6.0, 20.0, IVORY, "#F1E6DA"),
        P("Foundation Stick", "ستيك فاونديشن", 23, "stick", 4, 4.2, 17.0, IVORY, "#8A5A3C"),
    ]),
    ("T2", "الخدود والإضاءة · Cheek & Glow", [
        P("Perfect Blur", "بيرفكت بلر", 24, "compact", 1, 14.0, 14.0, "#F4C9CF", "#F2C2C8"),
        P("Heart Blush", "بلاشر القلب", 24, "heart", 2, 11.5, 11.0, "#E8736F", "#E4655F"),
        P("HALO Highlighter", "هايلايتر هالو", 24, "square", 1, 11.3, 12.7, "#EDEBF0", "#D9A36F"),
        P("Highlighter", "هايلايتر", 24, "compact", 2, 10.5, 10.5, "#EFE9E6", "#EAD9C6"),
    ]),
    ("T3", "الشفاه · Lips", [
        P("Vibe Out", "فايب أوت", 14, "wand", 2, 5.5, 17.5, "#C98663", "#B9775E"),
        P("Glossy Lip", "قلوسي", 14, "wand", 2, 5.2, 16.5, "#D8423F", "#E05A3A"),
        P("Clear Gloss", "ملمع شفاف", 14, "wand", 2, 5.2, 18.5, "#F3B6C9", "#E6E1EA"),
        P("Rod Rouge", "رود روج", 13.5, "wand", 2, 5.6, 16.0, "#F1A9C0", "#7E1F2C"),
        P("Holo Gloss", "ملمع هولو", 13.5, "wand", 2, 4.3, 19.0, LAV_XL, "#E6E9F2"),
        P("Lip Gloss Red", "ملمع أحمر", 13.5, "wand", 2, 5.0, 16.5, "#C8323A", "#B8282F"),
        P("Heart Gloss", "ملمع القلب", 13.5, "wand", 2, 4.5, 23.0, "#F7C6D6", "#D79A6A"),
    ]),
    ("T4", "الوجه والعيون · Face & Eyes", [
        P("Face Focus", "فيس فوكس", 18.5, "palette", 1, 17.5, 15.5, "#6B4A3C", "#6B4A3C"),
        P("Contour Palette", "باليت كونتور", 19.5, "palette", 1, 18.5, 15.0, "#5A3E33", "#5A3E33"),
        P("Face Palette", "باليت وجه", 18.5, "palette", 1, 17.5, 15.5, "#2E2A2E", "#2E2A2E"),
        P("Mascara", "ماسكارا", 13, "wand", 2, 2.4, 17.0, "#C9C6CC", "#B9B4BC"),
        P("Eyeliner", "آيلاينر", 13, "pencil", 3, 1.2, 18.0, "#D6D3D8", "#2E2A2E"),
        P("Brow Pencil", "قلم حواجب", 13.5, "pencil", 3, 1.5, 21.0, IVORY, "#3A2A25"),
    ]),
    ("T5", "باليتات الظلال · Eyeshadow (Hero)", [
        P("Eyeshadow Palette 01", "باليت ظلال ٠١", 24, "palette", 1, 22.0, 14.0, "#2E2A2E", "#2E2A2E"),
        P("Eyeshadow Palette 02", "باليت ظلال ٠٢", 24, "palette", 1, 22.0, 14.0, "#F2D33A", "#F2D33A"),
        P("Eyeshadow Palette 03", "باليت ظلال ٠٣", 24, "palette", 1, 22.0, 14.0, "#D9473A", "#D9473A"),
        P("Oh Darling", "أوه دارلنق", 24, "palette", 1, 22.0, 14.0, "#F5EBDD", "#F5EBDD"),
    ]),
    ("T6", "العطور والجسم · Scents & Body", [
        P("Star Dream", "ستار دريم", 17.5, "squeeze", 1, 7.0, 21.5, "#E2AE72", "#D9A066"),
        P("Cosmic Shine", "كوزميك شاين", 17.5, "squeeze", 1, 7.0, 21.5, "#E9A1A0", "#E58FAE"),
        P("Body Glow Brush", "فرشاة بودي جلو", 20, "brush", 1, 13.0, 16.5, "#F6B8D0", PINK_L),
        P("Setting Spray", "بخاخ تثبيت", 15, "spray", 1, 5.2, 26.0, IVORY, "#F2EEF2"),
        P("Body Mist", "معطر الجسم", 26, "mist", 2, 8.5, 19.0, "#F3D9C8", "#E9B9A0"),
    ]),
]
B.prepare(TIERS)
B.TIERS = TIERS
B.PREFIX = "KARA-Duo_display_C-KhuzamaArch"
B.TRAY_TIERS = (2, 3)
B.ROW_H = 5.6
B.NSHEETS = 3
B.PROF_FILL = "url(#gGold)"

B.NOTES = [
    "شكل جديد كلياً: عمودين مضيئين بتجاليد (Fluted) على الجانبين، وتاج بقوس سعودي مضيء في الأعلى بارتفاع ٢٤٨.",
    "بروفايل «شلال»: الأرفف ترجع لورا كل ما تطلع (عمق كامل ٤٩ تحت ← ارتداد ١٤ سم فوق)، فالعميلة تشوف كل رف من فوق.",
    "فقط صواني التستر مائلة ٢٠°، والمنتجات بكراتينها الأصلية واقفة مستقيمة؛ الأرفف العميقة (T1–T3) صفّين بريزر ٥ سم.",
    "مراية جانبية كاملة ٢٢ × ١٠٥ سم للتجربة، وإضاءة دافئة ٤٠٠٠ كلفن تحت كل رف، وخلفية عاجية مضيئة.",
    "الباليتات على مستوى النظر، والأطقم والبودرة في الرف الأعمق تحت، والعطور والبخاخات الطويلة فوق.",
    "المقاسات الخارجية ثابتة ١١٢ × ٤٩ × ٢٤٨ سم، وعرض العرض الداخلي ٩٦ سم بين العمودين.",
]

# ---------------------------------------------------------------- colours / defs
PIL_A, PIL_B, PIL_C = "#B99CC8", "#EADFF1", "#C8AFD6"
CROWN_A, CROWN_B = "#7A5C88", "#4E3658"
_orig_defs = B.defs


def defs_c():
    d = _orig_defs()
    d = d.replace('stop-color="#523b5c"', f'stop-color="{PIL_A}"').replace(f'stop-color="{MAUVE}"', f'stop-color="{PIL_B}"')
    d = d.replace(f'<stop offset=".55" stop-color="{LAV_XL}"/><stop offset="1" stop-color="{LAV_L}"/>',
                  '<stop offset=".6" stop-color="#FFFCF8"/><stop offset="1" stop-color="#F3ECE6"/>')
    extra = f'''
<linearGradient id="gPillar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PIL_A}"/><stop offset=".55" stop-color="{PIL_B}"/><stop offset="1" stop-color="{PIL_C}"/></linearGradient>
<linearGradient id="gPillarS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D8C5E2"/><stop offset="1" stop-color="#BDA2CB"/></linearGradient>
<linearGradient id="gCrown" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CROWN_A}"/><stop offset="1" stop-color="{CROWN_B}"/></linearGradient>
<linearGradient id="gMirror" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6F9FB"/><stop offset=".5" stop-color="#DDE5EB"/><stop offset="1" stop-color="#C9D3DB"/></linearGradient>
<radialGradient id="gIvory" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#FFFBF6"/><stop offset="1" stop-color="#F2EAE2"/></radialGradient>
'''
    return d.replace("</defs>", extra + "</defs>")


B.defs = defs_c


# ---------------------------------------------------------------- shared shapes
def arch_d(X, Z, x0, x1, zb, zs, za):
    """Saudi (ogee-pointed) arch: base zb, springing zs, apex za."""
    m = (x0 + x1) / 2
    w = x1 - x0
    return (f"M{f(X(x0))},{f(Z(zb))} L{f(X(x0))},{f(Z(zs))} "
            f"C{f(X(x0))},{f(Z(zs + (za - zs) * 0.62))} {f(X(x0 + w * 0.3))},{f(Z(za - (za - zs) * 0.12))} {f(X(m))},{f(Z(za))} "
            f"C{f(X(x1 - w * 0.3))},{f(Z(za - (za - zs) * 0.12))} {f(X(x1))},{f(Z(zs + (za - zs) * 0.62))} {f(X(x1))},{f(Z(zs))} "
            f"L{f(X(x1))},{f(Z(zb))} Z")


def crown_face(sv, X, Z, k):
    zb = TOP_Z + PROF_UP
    sv.path(arch_d(X, Z, SIDE - 0.1, W - SIDE + 0.1, zb, CROWN_SPRING, H), "url(#gGoldV)")
    sv.path(arch_d(X, Z, SIDE + 0.9, W - SIDE - 0.9, zb, CROWN_SPRING, H - 1.1), "url(#gCrown)")
    sv.path(arch_d(X, Z, SIDE + 5.2, W - SIDE - 5.2, zb + 3.0, CROWN_SPRING - 1, H - 5.0), "url(#gGoldV)")
    sv.path(arch_d(X, Z, SIDE + 5.8, W - SIDE - 5.8, zb + 3.6, CROWN_SPRING - 1, H - 5.8), "url(#gArch)")
    B.logo(sv, X(W / 2), Z(zb + 17.2), 7.0 * k, MAUVE)
    sv.ar(X(W / 2), Z(zb + 7.6), "صُنع ليعتني بجمالك", 3.4 * k, MAUVE, "middle", 700)
    sv.add(f'<use href="#kh" transform="translate({f(X(W / 2))} {f(Z(H - 10.2))}) scale({f(k * 0.9)})"/>')
    for sx in (-27, 27):
        sv.add(f'<use href="#spark" transform="translate({f(X(W / 2 + sx))} {f(Z(zb + 15))}) scale({f(k * 0.75)})"/>')


def pillar_front(sv, X, Z, k, x0):
    z0, z1 = PLINTH - PROF_DN, PILLAR_TOP
    sv.rect(X(x0), Z(z1), SIDE * k, (z1 - z0) * k, "url(#gPillar)")
    for i in range(1, 8):
        xx = x0 + i
        sv.rect(X(xx) - 0.09 * k, Z(z1 - 1), 0.18 * k, (z1 - z0 - 2) * k, "#FFFFFF", None, extra='opacity=".45"')
        sv.rect(X(xx) + 0.09 * k, Z(z1 - 1), 0.12 * k, (z1 - z0 - 2) * k, "#8E6FA0", None, extra='opacity=".25"')
    inner = x0 + SIDE if x0 == 0 else x0
    sv.rect(X(inner) - (0.35 * k if x0 == 0 else 0), Z(z1), 0.35 * k, (z1 - z0) * k, "url(#gGoldV)")
    slot = inner - 1.6 if x0 == 0 else inner + 1.0
    sv.rect(X(slot), Z(z1 - 6), 0.6 * k, (z1 - z0 - 12) * k, "#FFFFFF")
    # cap + finial
    sv.rect(X(x0 - 0.6), Z(z1 + CAP_T), (SIDE + 1.2) * k, CAP_T * k, "url(#gGold)", GOLD_D, 0.08, rx=0.4 * k)
    sv.circle(X(x0 + SIDE / 2), Z(z1 + CAP_T + 1.7), 1.6 * k, "url(#gGold)", GOLD_D, 0.08)


# ---------------------------------------------------------------- front elevation (option C)
def front_elevation_c(sv, ox, oy, k, colour=True):
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    sv.ellipse(X(W / 2), Z(0) + 0.6, W * k * 0.56, 1.6, "#00000016")
    sv.rect(X(SIDE), Z(TOP_Z), IW * k, (TOP_Z - B.DRAWER_TOP) * k, "url(#gIvory)")
    for i, z0 in enumerate(TIER_Z):
        B.draw_tier_front(sv, X(SIDE), oy, k, z0, TIERS[i])
    sv.rect(X(SIDE), Z(TOP_Z + PROF_UP), IW * k, (PROF_UP + PROF_DN) * k, "url(#gGold)", GOLD_D, 0.08)
    sv.rect(X(SIDE), Z(TOP_Z - PROF_DN), IW * k, 9 * k, "url(#gWash)")
    crown_face(sv, X, Z, k)
    pillar_front(sv, X, Z, k, 0.0)
    pillar_front(sv, X, Z, k, W - SIDE)
    pt = PLINTH - PROF_DN
    sv.rect(X(1.5), Z(pt), (W - 3) * k, pt * k, "#4E3658")
    sv.rect(X(1.5), Z(pt), (W - 3) * k, 0.35 * k, "url(#gGoldV)")
    sv.ellipse(X(W / 2), Z(0.5), W * k * 0.4, 0.9 * k, LAV, None, extra='opacity=".45"')


# ---------------------------------------------------------------- side elevation (right face, front at left)
def side_profile_pts(Y, Z, z0=PLINTH - PROF_DN, z1=PILLAR_TOP, steps=60):
    pts = [(Y(rf(z0 + (z1 - z0) * i / steps)), Z(z0 + (z1 - z0) * i / steps)) for i in range(steps + 1)]
    return pts + [(Y(D), Z(z1)), (Y(D), Z(z0))]


def side_elevation(sv, ox, oy, k):
    Y = lambda y: ox + y * k
    Z = lambda z: oy - z * k
    sv.ellipse(Y(D / 2), Z(0) + 0.6, D * k * 0.6, 1.4, "#00000016")
    sv.rect(Y(CROWN_Y0), Z(H), (CROWN_Y1 - CROWN_Y0) * k, (H - PILLAR_TOP) * k, "url(#gCrown)")
    sv.rect(Y(CROWN_Y0), Z(H), (CROWN_Y1 - CROWN_Y0) * k, 0.5 * k, "url(#gGoldV)")
    sv.poly(side_profile_pts(Y, Z), "url(#gPillarS)", LINE, 0.3)
    yt = rf(PILLAR_TOP)
    sv.rect(Y(yt - 0.6), Z(PILLAR_TOP + CAP_T), (D - yt + 1.2) * k, CAP_T * k, "url(#gGold)", GOLD_D, 0.1, rx=0.4 * k)
    sv.circle(Y(yt + SIDE / 2), Z(PILLAR_TOP + CAP_T + 1.7), 1.6 * k, "url(#gGold)", GOLD_D, 0.08)
    # gold front edge line following the curve
    pts = [(Y(rf(z) + 0.2), Z(z)) for z in [PLINTH - PROF_DN + i * (PILLAR_TOP - PLINTH + PROF_DN) / 60 for i in range(61)]]
    sv.poly(pts, "none", GOLD, 0.35 * k, close=False)
    # mirror
    y0, y1, z0, z1 = MIRROR
    sv.rect(Y(y0 - 1), Z(z1 + 1), (y1 - y0 + 2) * k, (z1 - z0 + 2) * k, "url(#gGold)", GOLD_D, 0.1, rx=3.4 * k)
    sv.rect(Y(y0), Z(z1), (y1 - y0) * k, (z1 - z0) * k, "url(#gMirror)", "#9AA7B1", 0.1, rx=2.6 * k)
    for t in (0.25, 0.42):
        sv.line(Y(y0 + 2), Z(z0 + (z1 - z0) * t), Y(y1 - 2), Z(z0 + (z1 - z0) * (t + 0.18)), "#FFFFFF", 0.6 * k, extra='opacity=".7"')
    # plinth
    pt = PLINTH - PROF_DN
    sv.rect(Y(3), Z(pt), (D - 6) * k, pt * k, "#4E3658")
    sv.rect(Y(3), Z(pt), (D - 6) * k, 0.35 * k, "url(#gGoldV)")
    sv.line(Y(-8), Z(0), Y(D + 8), Z(0), LINE, 0.35)


# ---------------------------------------------------------------- section A-A (waterfall)
def section_c(sv, ox, oy, k):
    Y = lambda y: ox + y * k
    Z = lambda z: oy - z * k
    sv.poly(side_profile_pts(Y, Z), "#F6F1F8", None)
    sv.rect(Y(BACK), Z(PILLAR_TOP), (D - BACK) * k, (PILLAR_TOP - PLINTH + PROF_DN) * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(LBOX), Z(TOP_Z), 0.5 * k, (TOP_Z - B.DRAWER_TOP) * k, "url(#hAcr)", LAV_D, 0.2)
    sv.rect(Y(LBOX), Z(TOP_Z), (BACK - LBOX) * k, (TOP_Z - B.DRAWER_TOP) * k, "none", LINE, 0.12)
    for i, z0 in enumerate(TIER_Z):
        r = rf(z0)
        a0, split, a1 = stock_split(z0)
        sv.rect(Y(r + B.PROF_Y), Z(z0 + BT), (BACK - r - B.PROF_Y) * k, BT * k, "url(#hMDF)", LINE, 0.25)
        sv.rect(Y(r), Z(z0 + PROF_UP), B.PROF_Y * k, (PROF_UP + PROF_DN) * k, "url(#gGold)", LINE, 0.25)
        sv.rect(Y(r + B.PROF_Y), Z(z0), 1.6 * k, 0.9 * k, "#FFF6D8", LINE, 0.12)
        ang = math.radians(B.TRAY_ANG)
        t0 = (Y(r + B.TRAY_Y0), Z(z0 + PROF_UP))
        t1 = (Y(r + B.TRAY_Y1), Z(z0 + PROF_UP + TRAY_RISE))
        nx, nz = -math.sin(ang) * B.TRAY_T * k, -math.cos(ang) * B.TRAY_T * k
        sv.poly([t0, t1, (t1[0] + nx, t1[1] + nz), (t0[0] + nx, t0[1] + nz)], "url(#hSolid)", LINE, 0.25)
        sv.poly([(Y(r + B.TRAY_Y0 + 1), Z(z0 + BT)), (Y(r + B.TRAY_Y1 - 0.4), Z(z0 + BT)),
                 (Y(r + B.TRAY_Y1 - 0.4), Z(z0 + PROF_UP + TRAY_RISE - 0.4))], "#E9E1EC", LINE, 0.12)
        sv.rect(Y(r + B.LIP_Y0), Z(z0 + 9.0), (B.LIP_Y1 - B.LIP_Y0) * k, (9.0 - BT) * k, "url(#hAcr)", LAV_D, 0.2)
        prod = [b for b in TIERS[i][2]][0]
        hA = min(prod["bh"], PITCH - BT - PROF_DN - 0.5)
        endA = split if split else a1
        sv.rect(Y(a0 + 0.6), Z(z0 + BT + hA), (endA - a0 - 1.2) * k, hA * k, "none", PINK, 0.2, extra='stroke-dasharray="1.2 .7"')
        if split:
            sv.rect(Y(split), Z(z0 + BT + B.DECKB_H), (a1 - split) * k, BT * k, "url(#hMDF)", LINE, 0.2)
            sv.rect(Y(split), Z(z0 + BT + B.DECKB_H - BT), BT * k, (B.DECKB_H - BT) * k, "url(#hMDF)", LINE, 0.15)
            hB = min(prod["bh"], PITCH - 2 * BT - B.DECKB_H - 0.5)
            sv.rect(Y(split + 0.6), Z(z0 + BT + B.DECKB_H + hB), (a1 - split - 1.2) * k, hB * k, "none", PINK, 0.2, extra='stroke-dasharray="1.2 .7"')
        sv.rect(Y(LBOX + 1.2), Z(z0 + PITCH - 1), 0.9 * k, 0.9 * k, "#FFF6D8", LINE, 0.1)
    # top board + crown + hood
    r6 = rf(TOP_Z)
    sv.rect(Y(r6 + B.PROF_Y), Z(TOP_Z + BT), (BACK - r6 - B.PROF_Y) * k, BT * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Y(r6), Z(TOP_Z + PROF_UP), B.PROF_Y * k, (PROF_UP + PROF_DN) * k, "url(#gGold)", LINE, 0.25)
    zb = TOP_Z + PROF_UP
    sv.rect(Y(CROWN_Y0), Z(H), 1.0 * k, (H - zb) * k, "url(#hAcr)", LAV_D, 0.2)
    sv.rect(Y(CROWN_Y0 + 1), Z(H), (CROWN_Y1 - CROWN_Y0 - 1) * k, (H - zb) * k, "none", LINE, 0.2)
    sv.rect(Y(CROWN_Y1), Z(PILLAR_TOP), (BACK - CROWN_Y1) * k, (PILLAR_TOP - zb) * k, "none", LINE, 0.18)
    sv.rect(Y(30), Z(zb + 12), 12 * k, 4 * k, "#DDD", LINE, 0.15)
    sv.text(Y(36), Z(zb + 12) - 1.0, "24V DRIVER", 1.6, INK, "middle", weight=600)
    for zz in (zb + 8, zb + 22, zb + 32):
        sv.rect(Y(CROWN_Y1 - 1.2), Z(zz), 0.9 * k, 0.9 * k, "#FFF6D8", LINE, 0.12)
    # plinth + feet
    pt = PLINTH - PROF_DN
    sv.rect(Y(3), Z(pt), (D - 6) * k, (pt - 2) * k, "#4E3658", LINE, 0.2)
    for y in (6, D - 6):
        sv.rect(Y(y - 1), Z(2), 2 * k, 2 * k, "#888", LINE, 0.12)
        sv.rect(Y(y - 1.8), Z(0.4), 3.6 * k, 0.4 * k, "#555")
    sv.poly(side_profile_pts(Y, Z), "none", LINE, 0.35)
    sv.line(Y(-8), Z(0), Y(D + 8), Z(0), LINE, 0.35)
    for i in range(30):
        x = Y(-8) + i * 2.2 * k
        if x < Y(D + 8) - 2:
            sv.line(x, Z(0), x - 2, Z(0) + 2, LINE, 0.12)


# ---------------------------------------------------------------- 3D view (axonometric, NTS)
YAW, PITCH_V = math.radians(30), math.radians(14)
CA, SA, CB, SB = math.cos(YAW), math.sin(YAW), math.cos(PITCH_V), math.sin(PITCH_V)


class Iso:
    def __init__(s, sv, ox, oy, sc):
        s.sv, s.ox, s.oy, s.s = sv, ox, oy, sc

    def p(s, x, y, z):
        u = x * CA + y * SA
        v = z * CB + (-x * SA + y * CA) * SB
        return (s.ox + u * s.s, s.oy - v * s.s)

    def quad(s, pts3, fill, stroke=None, sw=0.1, extra=""):
        s.sv.poly([s.p(*q) for q in pts3], fill, stroke, sw, extra=extra)

    def front_plane(s, y0):
        """open <g> mapping local (x cm, -z cm) onto plane y = y0."""
        sc = s.s
        m = (sc * CA, sc * SA * SB, 0, sc * CB, s.ox + sc * y0 * SA, s.oy - sc * y0 * CA * SB)
        s.sv.add(f'<g transform="matrix({",".join(f(v) for v in m)})">')

    def side_plane(s, x0):
        """open <g> mapping local (y cm, -z cm) onto plane x = x0."""
        sc = s.s
        m = (sc * SA, -sc * CA * SB, 0, sc * CB, s.ox + sc * x0 * CA, s.oy + sc * x0 * SA * SB)
        s.sv.add(f'<g transform="matrix({",".join(f(v) for v in m)})">')

    def end(s):
        s.sv.add("</g>")


def view3d(sv, ox, oy, sc):
    I = Iso(sv, ox, oy, sc)
    sv.ellipse(*I.p(W / 2, D / 2, 0), W * sc * 0.62, D * sc * 0.42, "#00000014")
    # back light box + left pillar inner face + hood top
    I.quad([(SIDE, LBOX, B.DRAWER_TOP), (W - SIDE, LBOX, B.DRAWER_TOP), (W - SIDE, LBOX, TOP_Z), (SIDE, LBOX, TOP_Z)], "#FFF9F2")
    zs = [PLINTH - PROF_DN + i * (PILLAR_TOP - PLINTH + PROF_DN) / 40 for i in range(41)]
    I.quad([(SIDE, rf(z), z) for z in zs] + [(SIDE, D, PILLAR_TOP), (SIDE, D, PLINTH - PROF_DN)], "#CDB5DA")
    I.quad([(SIDE, CROWN_Y1, PILLAR_TOP), (W - SIDE, CROWN_Y1, PILLAR_TOP), (W - SIDE, BACK, PILLAR_TOP), (SIDE, BACK, PILLAR_TOP)], "#D9CCE0")
    for i in range(B.NT - 1, -1, -1):
        z0 = TIER_Z[i]
        r = rf(z0)
        a0, split, a1 = stock_split(z0)
        t = TIERS[i]
        I.quad([(SIDE, r + B.PROF_Y, z0 + BT), (W - SIDE, r + B.PROF_Y, z0 + BT), (W - SIDE, LBOX, z0 + BT), (SIDE, LBOX, z0 + BT)], "#F3ECE5")
        # wash on back
        I.quad([(SIDE, LBOX - 0.1, z0 + PITCH - PROF_DN), (W - SIDE, LBOX - 0.1, z0 + PITCH - PROF_DN),
                (W - SIDE, LBOX - 0.1, z0 + PITCH - 12), (SIDE, LBOX - 0.1, z0 + PITCH - 12)], "#FFFFFF", extra='opacity=".6"')
        planes = ([(split, z0 + BT + B.DECKB_H, True)] if split else []) + [(a0, z0 + BT, False)]
        for (py, zbase, rear) in planes:
            if rear:
                I.quad([(SIDE, split, z0 + BT + B.DECKB_H), (W - SIDE, split, z0 + BT + B.DECKB_H),
                        (W - SIDE, split, z0 + BT), (SIDE, split, z0 + BT)], "#E9E0D8")
            I.front_plane(py)
            x = SIDE
            for bay in t[2]:
                bw = bay["w"]
                gap = 0.4 if rear else 0.8
                n = max(1, int((bw - 1.5) // (bay["bw"] + gap)))
                tot = n * bay["bw"] + (n - 1) * gap
                sx = x + (bw - tot) / 2
                hmax = PITCH - BT - (B.DECKB_H if rear else 0) - BT
                for j in range(n):
                    B.draw_box(sv, sx + j * (bay["bw"] + gap), -zbase, bay["bw"], min(bay["bh"], hmax), bay["col"], 1.0)
                x += bw
            I.end()
        # tester tray
        I.quad([(SIDE, r + B.TRAY_Y0, z0 + PROF_UP), (W - SIDE, r + B.TRAY_Y0, z0 + PROF_UP),
                (W - SIDE, r + B.TRAY_Y1, z0 + PROF_UP + TRAY_RISE), (SIDE, r + B.TRAY_Y1, z0 + PROF_UP + TRAY_RISE)], "#FFFFFF", "#00000022", 0.08)
        ty = r + B.TRAY_Y0 + (B.TRAY_Y1 - B.TRAY_Y0) * 0.62
        tz = z0 + PROF_UP + TRAY_RISE * 0.62
        I.front_plane(ty)
        x = SIDE
        for bay in t[2]:
            for cx in B.tester_slots(bay, x, 1.0):
                if bay["kind"] not in ("palette", "kit", "compact", "square", "heart", "jar"):
                    sv.ellipse(cx, -tz, B.cup_w(bay) / 2 + 0.5, 0.5, GOLD)
                B.draw_tester(sv, bay, cx, -tz, 1.0)
            x += bay["w"]
        I.end()
        # bezel
        I.quad([(SIDE, r, z0 + PROF_UP), (W - SIDE, r, z0 + PROF_UP), (W - SIDE, r + B.PROF_Y, z0 + PROF_UP), (SIDE, r + B.PROF_Y, z0 + PROF_UP)], GOLD_L)
        I.quad([(SIDE, r, z0 - PROF_DN), (W - SIDE, r, z0 - PROF_DN), (W - SIDE, r, z0 + PROF_UP), (SIDE, r, z0 + PROF_UP)], "url(#gGold)")
        I.front_plane(r - 0.05)
        sv.rect(SIDE, -(z0 + PROF_UP) + 0.55, IW, 1.6, "#FFFFFF", None, extra='opacity=".85"')
        I.end()
    # top board bezel
    r6 = rf(TOP_Z)
    I.quad([(SIDE, r6, TOP_Z - PROF_DN), (W - SIDE, r6, TOP_Z - PROF_DN), (W - SIDE, r6, TOP_Z + PROF_UP), (SIDE, r6, TOP_Z + PROF_UP)], "url(#gGold)")
    # crown: right return + face
    I.quad([(W - SIDE, CROWN_Y0, TOP_Z + PROF_UP), (W - SIDE, CROWN_Y1, TOP_Z + PROF_UP), (W - SIDE, CROWN_Y1, CROWN_SPRING), (W - SIDE, CROWN_Y0, CROWN_SPRING)], CROWN_B)
    I.front_plane(CROWN_Y0)
    crown_face(sv, lambda x: x, lambda z: -z, 1.0)
    I.end()
    # left pillar front ribbon
    for x0 in (0.0, W - SIDE):
        pts = [(x0, rf(z), z) for z in zs] + [(x0 + SIDE, rf(z), z) for z in reversed(zs)]
        I.quad(pts, "url(#gPillar)")
        for xx in range(1, 8):
            sv.poly([I.p(x0 + xx, rf(z), z) for z in zs], "none", "#FFFFFF", 0.18, close=False, extra='opacity=".55"')
        sv.poly([I.p(x0 + (SIDE if x0 == 0 else 0), rf(z), z) for z in zs], "none", GOLD, 0.35, close=False)
    # right outer face + mirror
    I.quad([(W, rf(z), z) for z in zs] + [(W, D, PILLAR_TOP), (W, D, PLINTH - PROF_DN)], "url(#gPillarS)", LINE, 0.15)
    I.side_plane(W)
    y0, y1, mz0, mz1 = MIRROR
    sv.rect(y0 - 1, -(mz1 + 1), y1 - y0 + 2, mz1 - mz0 + 2, "url(#gGold)", None, rx=3.4)
    sv.rect(y0, -mz1, y1 - y0, mz1 - mz0, "url(#gMirror)", None, rx=2.6)
    for tt in (0.25, 0.42):
        sv.line(y0 + 2, -(mz0 + (mz1 - mz0) * tt), y1 - 2, -(mz0 + (mz1 - mz0) * (tt + 0.18)), "#FFFFFF", 0.6, extra='opacity=".7"')
    I.end()
    # caps & finials
    for x0 in (0.0, W - SIDE):
        yt = rf(PILLAR_TOP)
        I.quad([(x0 - 0.6, yt - 0.6, PILLAR_TOP + CAP_T), (x0 + SIDE + 0.6, yt - 0.6, PILLAR_TOP + CAP_T),
                (x0 + SIDE + 0.6, D + 0.6, PILLAR_TOP + CAP_T), (x0 - 0.6, D + 0.6, PILLAR_TOP + CAP_T)], GOLD_L, GOLD_D, 0.1)
        I.quad([(x0 - 0.6, yt - 0.6, PILLAR_TOP), (x0 + SIDE + 0.6, yt - 0.6, PILLAR_TOP),
                (x0 + SIDE + 0.6, yt - 0.6, PILLAR_TOP + CAP_T), (x0 - 0.6, yt - 0.6, PILLAR_TOP + CAP_T)], "url(#gGold)")
        sv.circle(*I.p(x0 + SIDE / 2, yt + 4, PILLAR_TOP + CAP_T + 1.7), 1.6 * sc, "url(#gGold)", GOLD_D, 0.1)
    I.quad([(W + 0.6, yt - 0.6, PILLAR_TOP), (W + 0.6, D + 0.6, PILLAR_TOP), (W + 0.6, D + 0.6, PILLAR_TOP + CAP_T), (W + 0.6, yt - 0.6, PILLAR_TOP + CAP_T)], GOLD_D)
    # plinth
    pt = PLINTH - PROF_DN
    I.quad([(1.5, 3, 0), (W - 1.5, 3, 0), (W - 1.5, 3, pt), (1.5, 3, pt)], "#4E3658")
    I.quad([(W - 1.5, 3, 0), (W - 1.5, D - 3, 0), (W - 1.5, D - 3, pt), (W - 1.5, 3, pt)], "#3A2843")
    I.quad([(1.5, 3, pt - 0.35), (W - 1.5, 3, pt - 0.35), (W - 1.5, 3, pt), (1.5, 3, pt)], GOLD)


# ---------------------------------------------------------------- sheets
def legend(sv, lx, ly, wdt, items, sp=5.4):
    sv.text(lx, ly, "MATERIALS & FINISHES", 3.4, INK, weight=700, ls=0.3)
    sv.ar(lx + wdt, ly, "الخامات والتشطيبات", 3.6, MAUVE, "right", 700)
    sv.line(lx, ly + 1.6, lx + wdt, ly + 1.6, INK, 0.3)
    for i, (en, ar) in enumerate(items):
        yy = ly + 7.0 + i * sp
        bubble(sv, lx + 2.2, yy - 1.0, i + 1, 2.0)
        sv.text(lx + 6, yy, en, 2.2, INK)
        sv.ar(lx + wdt, yy, ar, 2.25, MAUVE, "right", 600)


LEGEND_C = [
    ("Pillars MDF 36 mm, CNC-fluted 10 mm, high-gloss PU Lavender, LED light slot", "عمودين MDF بتجاليد CNC لاكيه لامع لافندر + شق إضاءة"),
    ("Shelf decks MDF 18 mm, satin lacquer Ivory #FAF7F8", "أرفف MDF ١٨مم لاكيه ساتان عاجي"),
    ("Tester tray 12 mm ivory solid surface, 20°, CNC cups, UV-print names", "صينية تستر كوريان عاجي مائلة ٢٠° وطباعة الأسماء"),
    ("Tester rings 3 mm rose-gold mirror acrylic + magnet / anti-theft cable", "حلقات روز جولد + مغناطيس وسلك حماية"),
    ("Front bezel 50 mm brushed champagne aluminium, price-strip channel", "واجهة رف ألومنيوم شامبين ٥سم بمجرى أسعار"),
    ("LED 24 V, 4000 K, CRI ≥ 95, concealed in bezel", "إضاءة LED مخفية ٤٠٠٠ كلفن"),
    ("Back light box 5 mm opal acrylic, warm ivory, edge-lit", "خلفية عاجية مضيئة أكريليك أوبال ٥مم"),
    ("Tray back-stop + bay dividers 3 mm clear acrylic", "مصد خلفي وفواصل أكريليك شفاف"),
    ("Rear riser +50 mm on deep tiers T1–T3 (two stock rows)", "ريزر ٥سم في الأرفف العميقة T1–T3"),
    ("Crown: Saudi-arch lightbox, Mauve lacquer frame, gold edge, raised acrylic logo", "تاج بقوس سعودي مضيء، إطار موف وحافة ذهبية وشعار بارز"),
    ("Side mirror 220 × 1050 mm, 4 mm silver float + safety film, champagne frame", "مراية جانبية ٢٢×١٠٥سم بإطار شامبين"),
    ("Plinth mauve, champagne kick + levelling feet; pillar caps & finials champagne", "قاعدة موف بخط شامبين وأرجل تسوية + تيجان ذهبية للأعمدة"),
]
B.LEGEND = LEGEND_C

SPECS = [
    ("Overall", "الأبعاد الكلية", "112 W × 49 D × 248 H cm"),
    ("Display width", "عرض العرض", "96 cm between pillars"),
    ("Tiers", "الأرفف", "6 × 33 cm · waterfall recess 0 → 14 cm"),
    ("Testers / stock", "التستر / المخزون", "tray 20° · boxed stock upright"),
    ("Crown", "التاج", "Saudi-arch lightbox · apex 248"),
    ("Mirror", "المراية", "220 × 1050 mm · right side"),
    ("Lighting", "الإضاءة", "24 V LED ≈ 150 W · 1 × 220 V plug"),
    ("Est. weight", "الوزن التقريبي", "≈ 140 kg empty"),
]


def specs_box(sv, x, y, w):
    sv.text(x, y, "KEY SPECIFICATIONS", 3.4, INK, weight=700, ls=0.3)
    sv.ar(x + w, y, "المواصفات الأساسية", 3.6, MAUVE, "right", 700)
    sv.line(x, y + 1.6, x + w, y + 1.6, INK, 0.3)
    for i, (en, ar, v) in enumerate(SPECS):
        yy = y + 4 + i * 6.4
        sv.rect(x, yy, w, 6.4, "#FFFFFF" if i % 2 else LAV_XL)
        sv.text(x + 2, yy + 4.3, en.upper(), 2.1, "#6B6070", weight=700, ls=0.2)
        sv.text(x + 48, yy + 4.4, v, 2.7, INK, weight=600)
        sv.ar(x + w - 2, yy + 4.4, ar, 2.5, MAUVE, "right", 700)


def sheet1_c():
    sv = Svg()
    B.frame(sv, 1, "General Arrangement — Front Elevation & Section", "المخطط العام — الواجهة والقطاع", "1:5 @A1")
    k = 2.0
    ox, oy = 70.0, 556.0
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    front_elevation_c(sv, ox, oy, k)
    view_title(sv, 40, 30, "A", "FRONT ELEVATION", "الواجهة الأمامية", "SCALE 1:5")
    dim_h(sv, X(0), X(W), Z(H) - 10, Z(H), "112")
    dim_h(sv, X(SIDE), X(W - SIDE), Z(0) + 17, Z(0), "96 display width", above=False)
    dim_h(sv, X(0), X(SIDE), Z(0) + 9, Z(0), "8", above=False)
    dim_h(sv, X(W - SIDE), X(W), Z(0) + 9, Z(0), "8", above=False)
    chain = [0, PLINTH] + TIER_Z[1:] + [TOP_Z, CROWN_SPRING, PILLAR_TOP, H]
    xr = X(W) + 12
    for a, b_ in zip(chain[:-1], chain[1:]):
        dim_v(sv, Z(a), Z(b_), xr, X(W), fmt(b_ - a), left=False)
    dim_v(sv, Z(0), Z(H), X(W) + 26, X(W), "248", left=False)
    for i, z0 in enumerate(TIER_Z):
        zc = Z(z0 + PITCH / 2)
        sv.rect(X(0) - 17, zc - 3, 11, 6, MAUVE, rx=1)
        sv.text(X(0) - 11.5, zc + 1.1, TIERS[i][0], 3.0, "#fff", "middle", weight=700)
        sv.text(X(0) - 11.5, zc + 6.2, f"+{fmt(z0 + PROF_UP)}", 2.0, DIM, "middle")
    sv.line(X(SIDE), Z(155), X(W + 4), Z(155), PINK, 0.25, "2 1.2")
    sv.text(X(W) + 1.5, Z(155) - 1.0, "EYE LEVEL 155", 1.7, PINK, weight=700)

    # section
    sx = 405.0
    section_c(sv, sx, oy, k)
    view_title(sv, 372, 30, "B", "SECTION A–A — WATERFALL PROFILE", "قطاع جانبي — بروفايل الشلال", "SCALE 1:5")
    Y = lambda y: sx + y * k
    dim_h(sv, Y(0), Y(D), Z(H) - 10, Z(H), "49")
    dim_h(sv, Y(0), Y(rf(TOP_Z)), Z(TOP_Z) + 0, None, fmt(rf(TOP_Z)), size=2.3)
    dim_v(sv, Z(0), Z(H), Y(D) + 24, Y(D), "248", left=False)
    for a, b_ in ((0, PLINTH), (TOP_Z, PILLAR_TOP), (PILLAR_TOP, H)):
        dim_v(sv, Z(a), Z(b_), Y(D) + 12, Y(D), fmt(b_ - a), left=False)
    for i, z0 in enumerate(TIER_Z):
        r = rf(z0)
        sv.text(Y(-3), Z(z0 + PITCH / 2), TIERS[i][0], 2.6, MAUVE, "end", weight=700)
        if r > 0.5:
            dim_h(sv, Y(0), Y(r), Z(z0 - PROF_DN) + 3.2, None, fmt(r), size=1.9, above=False)
        a0, split, a1 = stock_split(z0)
        sv.text(Y((a0 + a1) / 2), Z(z0 + PITCH - 4), "2 rows" if split else "1 row", 1.9, PINK, "middle", weight=700)
    sv.text(Y(D / 2), Z(0) + 14, "front ←   tiers step back 0 → 14 cm   → back", 2.2, "#6B6070", "middle")

    # specs + legend
    specs_box(sv, 520, 50, 300)
    sv.text(520, 118, "WHY THIS SHAPE", 3.2, INK, weight=700, ls=0.3)
    sv.ar(820, 118, "ليه الشكل ده", 3.4, MAUVE, "right", 700)
    sv.line(520, 119.6, 820, 119.6, INK, 0.3)
    why = ["العمودين المضيئين والتاج بالقوس السعودي يدوا الوحدة شكل معماري فخم وحصري لكارا دو (مش رفوف عادية).",
           "بروفايل الشلال: كل رف راجع لورا عن اللي تحته، فالتسترات كلها باينة من فوق والوحدة شكلها أخف.",
           "التستر بس مائل ٢٠° والكراتين الأصلية واقفة مستقيمة وراه — زي طلب العميل بالظبط.",
           "مراية كاملة على الجنب للتجربة، وإضاءة دافئة مخفية في كل رف وخلفية عاجية مضيئة.",
           "الباليتات على مستوى النظر، والأطقم والمنتجات التقيلة تحت في الرف الأعمق."]
    for i, t in enumerate(why):
        sv.ar(820, 126 + i * 5.6, "•  " + t, 2.45, INK, "right", 500)
    legend(sv, 520, 166, 300, LEGEND_C, 5.4)
    sv.rect(520, 240, 300, 0, "none")
    return B.wrap("".join(sv.e))


def sheet2_c():
    sv = Svg()
    B.frame(sv, 2, "Side Elevation, 3D View, Plan & Details", "الجنب، منظور ثلاثي الأبعاد، المسقط والتفاصيل", "1:5 / 1:2.5 / NTS")
    k = 2.0
    oy = 556.0
    sx = 62.0
    side_elevation(sv, sx, oy, k)
    view_title(sv, 40, 30, "C", "SIDE ELEVATION (RIGHT)", "الجنب اليمين — المراية", "SCALE 1:5")
    Y = lambda y: sx + y * k
    Z = lambda z: oy - z * k
    dim_h(sv, Y(0), Y(D), Z(0) + 10, Z(0), "49", above=False)
    dim_h(sv, Y(0), Y(rf(PILLAR_TOP)), Z(PILLAR_TOP) - 8, Z(PILLAR_TOP), fmt(rf(PILLAR_TOP)), size=2.2)
    y0, y1, z0m, z1m = MIRROR
    dim_h(sv, Y(y0), Y(y1), Z(z1m) - 6, Z(z1m), fmt(y1 - y0), size=2.3)
    dim_v(sv, Z(z0m), Z(z1m), Y(D) + 8, Y(D), fmt(z1m - z0m), size=2.3, left=False)
    dim_v(sv, Z(0), Z(z0m), Y(D) + 8, Y(D), fmt(z0m), size=2.3, left=False)
    dim_v(sv, Z(0), Z(H), Y(D) + 18, Y(D), "248", left=False)
    sv.text(Y((y0 + y1) / 2), Z((z0m + z1m) / 2), "MIRROR", 2.6, "#5E6B75", "middle", weight=700, ls=0.4)
    sv.ar(Y((y0 + y1) / 2), Z((z0m + z1m) / 2) + 4.5, "مراية", 2.8, "#5E6B75", "middle", 700)
    sv.text(Y(-2), Z(0) + 18, "FRONT", 2.2, MAUVE, weight=700)

    # 3D
    view_title(sv, 200, 30, "3D", "AXONOMETRIC VIEW", "منظور ثلاثي الأبعاد", "NOT TO SCALE")
    view3d(sv, 214.0, 548.0, 1.9)

    # plan (top view)
    view_title(sv, 520, 30, "D", "PLAN — WATERFALL STEPS", "مسقط أفقي — درجات الشلال", "SCALE 1:5")
    px, py = 560.0, 160.0
    Xp = lambda x: px + x * k
    Yp = lambda y: py - y * k
    sv.rect(Xp(0), Yp(D), W * k, D * k, "#FBF8FB", LINE, 0.3)
    for x0 in (0, W - SIDE):
        sv.poly([(Xp(x0), Yp(0)), (Xp(x0 + SIDE), Yp(0)), (Xp(x0 + SIDE), Yp(D)), (Xp(x0), Yp(D))], "url(#hMDF)", LINE, 0.25)
    sv.rect(Xp(SIDE), Yp(D), IW * k, (D - BACK) * k, "url(#hMDF)", LINE, 0.25)
    sv.rect(Xp(SIDE), Yp(CROWN_Y1), IW * k, (CROWN_Y1 - CROWN_Y0) * k, "none", MAUVE, 0.3, extra='stroke-dasharray="2 1"')
    for i, z0 in enumerate(TIER_Z):
        r = rf(z0)
        sv.rect(Xp(SIDE), Yp(r + B.PROF_Y), IW * k, B.PROF_Y * k, "url(#gGold)", None, extra='opacity=".85"')
        sv.text(Xp(SIDE + 2 + i * 15.5), Yp(r) + 3.6 if i == 0 else Yp(r + B.PROF_Y) - 0.6, TIERS[i][0], 2.0, MAUVE, weight=700)
    sv.rect(Xp(W) + 0.6, Yp(MIRROR[1]), 1.0, (MIRROR[1] - MIRROR[0]) * k, "url(#gMirror)", "#7F8C96", 0.15)
    dim_h(sv, Xp(0), Xp(W), Yp(D) - 6, Yp(D), "112", size=2.3)
    dim_v(sv, Yp(0), Yp(D), Xp(W) + 12, Xp(W), "49", size=2.3, left=False)
    dim_v(sv, Yp(0), Yp(rf(TOP_Z)), Xp(0) - 6, Xp(0), fmt(rf(TOP_Z)), size=2.1)
    sv.text(Xp(W / 2), Yp(0) + 6, "FRONT / الواجهة", 2.4, MAUVE, "middle", weight=700)
    sv.text(Xp(W / 2), Yp(CROWN_Y1) - 1, "crown lightbox above", 1.8, MAUVE, "middle")

    # detail: generic tier section 1:2.5 (T1, no recess)
    view_title(sv, 520, 200, "E", "DETAIL — TIER SECTION (T1)", "تفصيلة الرف", "SCALE 1:2.5")
    k2 = 3.6
    dx, dy = 585.0, 360.0
    Yd = lambda y: dx + y * k2
    Zd = lambda z: dy - z * k2
    sv.add(f'<clipPath id="cpDetC"><rect x="{f(Yd(-12))}" y="{f(Zd(PITCH + 2))}" width="{f((D + 14) * k2)}" height="{f((PITCH + 5) * k2)}"/></clipPath><g clip-path="url(#cpDetC)">')
    sv.rect(Yd(0), Zd(PITCH + 2), D * k2, (PITCH + 5) * k2, "#F8F4F9")
    sv.rect(Yd(BACK), Zd(PITCH + 2), (D - BACK) * k2, (PITCH + 5) * k2, "url(#hMDF)", LINE, 0.25)
    sv.rect(Yd(LBOX), Zd(PITCH + 2), 0.5 * k2, (PITCH + 5) * k2, "url(#hAcr)", LAV_D, 0.2)
    B.draw_tier_section(sv, dx, dy, k2, 0.0, (TIERS[0][2][0]["bw"], min(TIERS[0][2][0]["bh"], 22)), detail=True)
    B.draw_tier_section(sv, dx, dy, k2, PITCH, None, detail=True)
    sv.add("</g>")
    for zz in (PITCH + 2.0, -3.0):
        sv.path(f"M{f(Yd(-1))},{f(Zd(zz))} L{f(Yd(20))},{f(Zd(zz))} l1.5,-2 l2,4 l1.5,-2 L{f(Yd(D + 1))},{f(Zd(zz))}", "none", INK, 0.2)
    pts = [0, B.PROF_Y, B.TRAY_Y1, B.LIP_Y1, B.DECKA_Y1, B.DECKB_Y1, B.LBOX_Y1, D]
    yb = Zd(-3) + 8
    for a, b_ in zip(pts[:-1], pts[1:]):
        dim_h(sv, Yd(a), Yd(b_), yb, Zd(-3) + 2, fmt(b_ - a), size=2.2, above=(b_ - a) >= 3)
    dim_h(sv, Yd(0), Yd(D), yb + 8, None, "49", size=2.4)
    xr = Yd(D) + 8
    for a, b_ in ((0, BT), (BT, BT + B.DECKB_H), (BT + B.DECKB_H, PITCH)):
        dim_v(sv, Zd(a), Zd(b_), xr, Yd(D), fmt(b_ - a), size=2.2, left=False)
    dim_v(sv, Zd(0), Zd(PITCH), xr + 9, Yd(D), fmt(PITCH) + " pitch", size=2.2, left=False)
    cxp, czp = Yd(B.TRAY_Y0), Zd(PROF_UP)
    rr = 9 * k2 * 0.6
    ang = math.radians(B.TRAY_ANG)
    sv.path(f"M{f(cxp + rr)},{f(czp)} A{f(rr)},{f(rr)} 0 0 0 {f(cxp + rr * math.cos(ang))},{f(czp - rr * math.sin(ang))}", "none", DIM, 0.2)
    sv.text(cxp + rr + 1.5, czp - 2.4, "20°", 2.8, DIM, weight=700)
    sv.text(Yd(B.DECKA_Y0 + 6), Zd(BT + 14), "STOCK — boxed, upright", 2.1, PINK, "middle", weight=700)
    sv.ar(Yd(B.DECKA_Y0 + 6), Zd(BT + 16.5), "مخزون بالكرتون — واقف", 2.3, PINK, "middle", 700)
    for (a, b_, n) in [((Yd(1.2), Zd(-1.2)), (Yd(-8), Zd(-5)), 5), ((Yd(9), Zd(PROF_UP + 2.8)), (Yd(4), Zd(18)), 3),
                       ((Yd(B.LIP_Y0 + 0.3), Zd(7)), (Yd(14), Zd(24)), 8), ((Yd(24), Zd(BT * 0.5)), (Yd(28), Zd(-6)), 2),
                       ((Yd(38), Zd(BT + B.DECKB_H - 0.5)), (Yd(40), Zd(-6)), 9), ((Yd(LBOX + 0.25), Zd(20)), (Yd(D) + 4, Zd(26)), 7)]:
        leader(sv, a[0], a[1], b_[0], b_[1], n)

    # waterfall table
    tx, ty = 520.0, 418.0
    sv.text(tx, ty, "WATERFALL SCHEDULE", 3.2, INK, weight=700, ls=0.3)
    sv.ar(tx + 300, ty, "جدول درجات الشلال", 3.4, MAUVE, "right", 700)
    hdr = ["TIER", "TRAY +cm", "RECESS cm", "STOCK DEPTH cm", "ROWS", "CATEGORY"]
    cw = [16, 24, 24, 34, 16, 186]
    yy = ty + 3
    sv.rect(tx, yy, 300, 6, MAUVE)
    xx = tx
    for h_, w_ in zip(hdr, cw):
        sv.text(xx + 1.5, yy + 4.2, h_, 2.0, "#fff", weight=700)
        xx += w_
    yy += 6
    for i in range(B.NT - 1, -1, -1):
        z0 = TIER_Z[i]
        a0, split, a1 = stock_split(z0)
        vals = [TIERS[i][0], fmt(z0 + PROF_UP), fmt(rf(z0)), fmt(a1 - a0), "2" if split else "1", TIERS[i][1]]
        sv.rect(tx, yy, 300, 5.6, "#FFFFFF" if i % 2 else LAV_XL)
        xx = tx
        for j, (v, w_) in enumerate(zip(vals, cw)):
            if j == 5:
                sv.text(xx + 1.5, yy + 3.9, v.split(" · ")[1], 2.2, INK, weight=600)
                sv.ar(tx + 298, yy + 4.0, v.split(" · ")[0], 2.3, MAUVE, "right", 700)
            else:
                sv.text(xx + 1.5, yy + 3.9, v, 2.3, INK, weight=700 if j == 0 else 500)
            xx += w_
        yy += 5.6
    sv.rect(tx, ty + 3, 300, yy - ty - 3, "none", INK, 0.3)
    return B.wrap("".join(sv.e))


def sheets():
    s1, s2 = sheet1_c(), sheet2_c()
    orig = B.frame
    B.frame = lambda sv, n, *a: orig(sv, 3, *a)
    s3 = B.sheet2()
    B.frame = orig
    return [("sheet01_GA", s1), ("sheet02_side-3D-details", s2), ("sheet03_planogram", s3)]


_orig_frame = B.frame


def frame_c(sv, sheet_no, title_en, title_ar, scale_txt):
    _orig_frame(sv, sheet_no, title_en, title_ar, scale_txt)
    bx, by = B.A1W - 16 - 86, 17
    sv.rect(bx, by, 86, 10, MAUVE, rx=1.5)
    sv.rect(bx, by, 86, 10, "none", GOLD, 0.4, rx=1.5)
    sv.text(bx + 43, by + 6.6, "OPTION C · KHUZAMA ARCH", 3.0, GOLD_L, "middle", weight=700, ls=0.35)


B.frame = frame_c
B.SHEETS = sheets

if __name__ == "__main__":
    B.main()
