#!/usr/bin/env python3
"""KARA Duo display unit — OPTION B "Atelier".

Same envelope (112 x 49 x 248 cm, header 37 + 6 x 33.5 + plinth 10) and the
same engineering as option A (build.py), restyled as a premium beauty-hall
fixture: high-gloss aubergine frame, white decks on a pure-white light box,
shade-matched tester coasters with gold TESTER collars, swappable campaign
tiles, clip-in price tickets, lavender light columns and a gold-mirror header.

    python3 display-stand/src/build_b.py
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402
from build import f, P, IVORY, LAV, LAV_L, LAV_XL, LAV_D, MAUVE, PINK, PINK_L, GOLD, GOLD_D, GOLD_L, INK, LINE  # noqa: E402

NIGHT = "#2A1E31"
NIGHT_D = "#1A1220"
NIGHT_L = "#3D2D47"

# ---------------------------------------------------------------- merchandising (bottom -> top)
TILE = lambda motif, en, ar: dict(en=f"Campaign — {en}", ar=f"صورة حملة — {ar}", w=12, kind="tile", nt=0,
                                  pw=12.0, ph=15.0, col="#ffffff", tcol="#ffffff", motif=motif, cap_en=en, cap_ar=ar)
TIERS = [
    ("T1", "الأساس · Base", [
        TILE("face", "BASE", "البشرة"),
        P("Primer", "برايمر", 30.5, "squeeze", 3, 6.0, 20.0, IVORY, "#F1E6DA"),
        P("Foundation Stick", "ستيك فاونديشن", 31, "stick", 4, 4.2, 17.0, IVORY, "#8A5A3C"),
        P("Loose Powder", "بودرة سائبة", 30.5, "jar", 2, 11.0, 9.5, "#F2C9B8", "#E9B9A4"),
    ]),
    ("T2", "الخدود والإضاءة · Cheek & Glow", [
        P("Perfect Blur", "بيرفكت بلر", 23, "compact", 1, 14.0, 14.0, "#F4C9CF", "#F2C2C8"),
        P("Heart Blush", "بلاشر القلب", 23, "heart", 2, 11.5, 11.0, "#E8736F", "#E4655F"),
        P("HALO Highlighter", "هايلايتر هالو", 23, "square", 1, 11.3, 12.7, "#EDEBF0", "#D9A36F"),
        P("Highlighter", "هايلايتر", 23, "compact", 2, 10.5, 10.5, "#EFE9E6", "#EAD9C6"),
        TILE("cheek", "GLOW", "الإشراقة"),
    ]),
    ("T3", "الشفاه · Lips", [
        P("Vibe Out", "فايب أوت", 15, "wand", 2, 5.5, 17.5, "#C98663", "#B9775E"),
        P("Glossy Lip", "قلوسي", 15, "wand", 2, 5.2, 16.5, "#D8423F", "#E05A3A"),
        P("Clear Gloss", "ملمع شفاف", 15, "wand", 2, 5.2, 18.5, "#F3B6C9", "#E6E1EA"),
        P("Rod Rouge", "رود روج", 15, "wand", 2, 5.6, 16.0, "#F1A9C0", "#7E1F2C"),
        P("Holo Gloss", "ملمع هولو", 14, "wand", 2, 4.3, 19.0, LAV_XL, "#E6E9F2"),
        P("Lip Gloss Red", "ملمع أحمر", 15, "wand", 2, 5.0, 16.5, "#C8323A", "#B8282F"),
        P("Heart Gloss", "ملمع القلب", 15, "wand", 2, 4.5, 23.0, "#F7C6D6", "#D79A6A"),
    ]),
    ("T4", "الوجه والعيون · Face & Eyes", [
        P("Face Focus", "فيس فوكس", 19, "palette", 1, 17.5, 15.5, "#6B4A3C", "#6B4A3C"),
        P("Contour Palette", "باليت كونتور", 19.5, "palette", 1, 18.5, 15.0, "#5A3E33", "#5A3E33"),
        P("Face Palette", "باليت وجه", 19, "palette", 1, 17.5, 15.5, "#2E2A2E", "#2E2A2E"),
        P("Mascara", "ماسكارا", 15.5, "wand", 2, 2.4, 17.0, "#C9C6CC", "#B9B4BC"),
        P("Eyeliner", "آيلاينر", 15, "pencil", 3, 1.2, 18.0, "#D6D3D8", "#2E2A2E"),
        P("Brow Pencil", "قلم حواجب", 16, "pencil", 3, 1.5, 21.0, IVORY, "#3A2A25"),
    ]),
    ("T5", "باليتات الظلال · Eyeshadow (Hero)", [
        TILE("eye", "EYES", "العيون"),
        P("Eyeshadow Palette 01", "باليت ظلال ٠١", 23, "palette", 1, 22.0, 14.0, "#2E2A2E", "#2E2A2E"),
        P("Eyeshadow Palette 02", "باليت ظلال ٠٢", 23, "palette", 1, 22.0, 14.0, "#F2D33A", "#F2D33A"),
        P("Eyeshadow Palette 03", "باليت ظلال ٠٣", 23, "palette", 1, 22.0, 14.0, "#D9473A", "#D9473A"),
        P("Oh Darling", "أوه دارلنق", 23, "palette", 1, 22.0, 14.0, "#F5EBDD", "#F5EBDD"),
    ]),
    ("T6", "المجموعات والعطور · Sets & Scents", [
        P("Body Glow Collection", "مجموعة بودي جلو", 25.5, "kit", 1, 24.0, 22.0, "#A22D6E", "#C93E82"),
        P("Star Dream", "ستار دريم", 13, "squeeze", 1, 7.0, 21.5, "#E2AE72", "#D9A066"),
        P("Cosmic Shine", "كوزميك شاين", 12, "squeeze", 1, 7.0, 21.5, "#E9A1A0", "#E58FAE"),
        P("Body Glow Brush", "فرشاة بودي جلو", 17, "brush", 1, 13.0, 16.5, "#F6B8D0", PINK_L),
        P("Setting Spray", "بخاخ تثبيت", 13.5, "spray", 1, 5.2, 26.0, IVORY, "#F2EEF2"),
        P("Body Mist", "معطر الجسم", 23, "mist", 2, 8.5, 19.0, "#F3D9C8", "#E9B9A0"),
    ]),
]
B.prepare(TIERS)
B.TIERS = TIERS
B.PREFIX = "KARA-Duo_display_B-Atelier"
B.PROF_FILL = "url(#gNight)"
B.PLAN_TIER, B.PLAN_TITLE, B.PLAN_TITLE_AR = 4, "PLAN AT TIER T5 (EYESHADOW · HERO)", "مسقط أفقي — رف الباليتات مع صورة الحملة"
B.TRAY_TIERS = (2, 3)
B.ROW_H = 5.5

B.LEGEND = [
    ("MDF 18 mm, sides 36 + 4 mm; high-gloss PU 'Kara Night' aubergine #2A1E31", "هيكل MDF لاكيه لامع باذنجاني داكن «كارا نايت»"),
    ("Shelf decks MDF 18 mm, white HPL top, white lacquered edges", "أرفف MDF بسطح HPL أبيض"),
    ("Tester tray 12 mm white solid surface, 20°, CNC cups, UV-printed names AR/EN", "صينية تستر كوريان أبيض مائلة ٢٠° وطباعة الأسماء"),
    ("Shade coasters 3 mm acrylic, colour-matched per shade, magnet + anti-theft cable", "حلقة أكريليك بلون كل درجة + مغناطيس وسلك حماية"),
    ("Front bezel 50 mm aubergine gloss, champagne top line, clip-in price tickets", "واجهة رف ٥سم باذنجاني بخط شامبين وبطاقات أسعار"),
    ("LED 24 V, 4000 K, CRI ≥ 95, concealed in bezel, washing the tier below", "إضاءة LED مخفية داخل واجهة الرف"),
    ("Back light box: 5 mm opal acrylic, pure white, edge-lit", "خلفية بيضاء مضيئة أكريليك أوبال ٥مم"),
    ("Tray back-stop + bay dividers 3 mm clear acrylic, adjustable", "مصد خلفي وفواصل أكريليك شفاف ٣مم"),
    ("Rear stock riser +50 mm, second row reads above the first", "ريزر خلفي ٥سم لصف المخزون الثاني"),
    ("Campaign tiles 120 × 150 mm, UV print on 3 mm acrylic, magnetic slot, swappable", "صور حملة ١٢×١٥سم أكريليك بمغناطيس — تتغير"),
    ("Tester collars: printed champagne-gold band 'TESTER · عينة تجربة'", "طوق ذهبي «TESTER · عينة تجربة» على كل تستر"),
    ("Side light columns 12 mm lavender acrylic; header logo champagne mirror acrylic", "أعمدة إضاءة لافندر بالجوانب + شعار مرآة شامبين"),
]
B.NOTES = [
    "تصميم «أتيليه» بمستوى وحدات ماركات المولات: هيكل باذنجاني لامع وأسطح بيضاء وخلفية بيضاء مضيئة تُبرز ألوان المنتجات.",
    "فقط صينية التستر مائلة ٢٠°، والمنتجات خلفها بكراتينها الأصلية واقفة مستقيمة في صفّين (الثاني مرفوع ٥ سم).",
    "كل تستر على حلقة بلون الدرجة نفسها + طوق ذهبي «عينة تجربة»، واسم المنتج مطبوع عربي/إنجليزي وبطاقة سعر على الواجهة.",
    "صور حملة كارا دو (١٢×١٥ سم) على ٣ أرفف بالتبادل يمين/يسار — مثبتة بمغناطيس وتتغير مع كل حملة.",
    "الباليتات على مستوى النظر (Hero)، والأطقم والعطور الطويلة بالأعلى لأنها تُرى من الأسفل، والأساس بالأسفل.",
    "أعمدة إضاءة لافندر في الجوانب + هيدر مضيء بشعار شامبين جولد ولوحة ذهبية «جرّبي قبل ما تختاري».",
]
B.REQ = [
    "١. القائمة النهائية للمنتجات (SKU) لكل رف + عدد الدرجات لكل منتج (يحدد عدد الحلقات الملونة).",
    "٢. كرتونة فعلية واحدة من كل منتج لتأكيد المقاسات المأخوذة من التصميم قبل التفريز.",
    "٣. ألوان الدرجات (HEX أو عينة) لكل تستر عشان نلوّن الحلقات بنفس الدرجة.",
    "٤. ملف الشعار الرسمي فيكتور (AI / SVG / PDF) — الشعار في المخطط تقريبي فقط.",
    "٥. أسماء المنتجات الرسمية عربي/إنجليزي كما تُطبع على الصينية، وأسعار البطاقات.",
    "٦. ٣ صور حملة (موديل) عالية الدقة: عيون، خدود/إشراقة، بشرة — للطباعة على البلاطات.",
    "٧. تأكيد ألوان الهوية بدرجات Pantone / RAL المعتمدة لدى المصنع.",
    "٨. مكان العرض (داخل مول/صيدلية) ونوع الكهرباء المتاحة ٢٢٠V لتحديد المحوّل.",
]

# ---------------------------------------------------------------- defs
_orig_defs = B.defs


def defs_b():
    d = _orig_defs()
    d = d.replace('stop-color="#523b5c"', f'stop-color="{NIGHT_D}"').replace(f'stop-color="{MAUVE}"', f'stop-color="{NIGHT_L}"')
    d = d.replace('stop-color="#735683"', f'stop-color="{NIGHT_L}"').replace('stop-color="#58405f"', f'stop-color="{NIGHT_D}"')
    d = d.replace(f'<stop offset=".55" stop-color="{LAV_XL}"/><stop offset="1" stop-color="{LAV_L}"/>',
                  '<stop offset=".6" stop-color="#FDFCFE"/><stop offset="1" stop-color="#EEE9F1"/>')
    extra = f'''
<linearGradient id="gNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NIGHT_L}"/><stop offset=".5" stop-color="{NIGHT}"/><stop offset="1" stop-color="{NIGHT_D}"/></linearGradient>
<linearGradient id="gNightH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A2A44"/><stop offset="1" stop-color="{NIGHT_D}"/></linearGradient>
<radialGradient id="gHalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{LAV}" stop-opacity=".55"/><stop offset="1" stop-color="{LAV}" stop-opacity="0"/></radialGradient>
<linearGradient id="gCol" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LAV}" stop-opacity="0"/><stop offset=".5" stop-color="#F3ECF6" stop-opacity="1"/><stop offset="1" stop-color="{LAV}" stop-opacity="0"/></linearGradient>
<linearGradient id="gPlaque" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3E1B9"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="#E9D2A4"/></linearGradient>
<linearGradient id="gT_eye" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{LAV}"/><stop offset="1" stop-color="{PINK_L}"/></linearGradient>
<linearGradient id="gT_cheek" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F8D9D2"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="gT_face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6EBDF"/><stop offset="1" stop-color="#D9B79A"/></linearGradient>
'''
    return d.replace("</defs>", extra + "</defs>")


B.defs = defs_b


# ---------------------------------------------------------------- helpers
def mix(hexc, t):
    """t>0 lighten toward white, t<0 darken toward black."""
    h = hexc.lstrip("#")[:6]
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if t >= 0:
        r, g, b = (int(c + (255 - c) * t) for c in (r, g, b))
    else:
        r, g, b = (int(c * (1 + t)) for c in (r, g, b))
    return f"#{r:02X}{g:02X}{b:02X}"


def shade(bay, i):
    seq = [0.0, 0.28, -0.22, 0.45, -0.35]
    base = bay["tcol"] if bay["kind"] not in ("compact", "square", "jar") else bay["col"]
    return mix(base, seq[i % len(seq)])


def tile_card(sv, bay, x0, ybase, k):
    """Campaign tile 12 x 15 cm leaning in its magnetic slot (front view)."""
    w, h = bay["pw"] * k, bay["ph"] * 0.97 * k
    x, y = x0 + (bay["w"] * k - w) / 2, ybase - h
    sv.rect(x - 0.35 * k, y - 0.35 * k, w + 0.7 * k, h + 0.7 * k, "url(#gGoldV)")
    sv.rect(x, y, w, h, f"url(#gT_{bay['motif']})")
    cid = f"cpT{int(x * 10)}{int(y * 10)}"
    sv.add(f'<clipPath id="{cid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"/></clipPath><g clip-path="url(#{cid})">')
    cx, cy = x + w / 2, y + h * 0.42
    m = bay["motif"]
    if m == "eye":
        ew, eh = w * 0.78, h * 0.26
        sv.path(f"M{f(cx - ew / 2)},{f(cy)} Q{f(cx)},{f(cy - eh)} {f(cx + ew / 2)},{f(cy)} Q{f(cx)},{f(cy + eh * 0.85)} {f(cx - ew / 2)},{f(cy)}Z", "#FFFFFF", MAUVE, 0.35)
        sv.circle(cx, cy - eh * 0.05, eh * 0.36, "#7C5A8C")
        sv.circle(cx, cy - eh * 0.05, eh * 0.16, NIGHT)
        sv.circle(cx + eh * 0.1, cy - eh * 0.17, eh * 0.06, "#FFFFFF")
        for i in range(7):
            t = (i + 0.5) / 7
            px = cx - ew / 2 + ew * t
            py = cy - eh * 4 * t * (1 - t) * 0.5
            sv.line(px, py, px + (t - 0.5) * 2.2 * k * 0.5, py - 1.2 * k * 0.5 - (0.6 - abs(t - 0.5)) * k * 0.9, MAUVE, 0.35)
        sv.path(f"M{f(cx - ew * 0.55)},{f(cy - eh * 0.9)} Q{f(cx)},{f(cy - eh * 1.75)} {f(cx + ew * 0.55)},{f(cy - eh * 1.05)}",
                "none", "#B07AA8", 1.2 * k * 0.5, 'stroke-linecap="round" opacity=".55"')
    elif m == "cheek":
        sv.circle(cx, cy, w * 0.34, "#FFFFFF", None, extra='opacity=".35"')
        sv.circle(cx, cy, w * 0.24, "#E86F8D", None, extra='opacity=".75"')
        hx, hy, hw = cx + w * 0.18, cy + h * 0.12, w * 0.22
        sv.path(f"M{f(hx)},{f(hy + hw * .45)} C{f(hx - hw * .6)},{f(hy)} {f(hx - hw * .45)},{f(hy - hw * .55)} {f(hx)},{f(hy - hw * .2)} "
                f"C{f(hx + hw * .45)},{f(hy - hw * .55)} {f(hx + hw * .6)},{f(hy)} {f(hx)},{f(hy + hw * .45)}Z", "#E4655F", "#FFFFFF", 0.3)
        for (dx, dy, sc) in ((-0.3, -0.28, 0.8), (0.32, -0.3, 0.6), (-0.26, 0.24, 0.5)):
            sv.add(f'<use href="#spark" transform="translate({f(cx + dx * w)} {f(cy + dy * h)}) scale({f(k * 0.5 * sc)})" style="fill:#fff"/>')
    else:  # face
        sv.ellipse(cx, cy + h * 0.02, w * 0.27, h * 0.29, "#F7E4D3", MAUVE, 0.3)
        sv.path(f"M{f(cx - w * 0.3)},{f(cy - h * 0.12)} Q{f(cx - w * 0.36)},{f(cy - h * 0.42)} {f(cx)},{f(cy - h * 0.38)} "
                f"Q{f(cx + w * 0.38)},{f(cy - h * 0.4)} {f(cx + w * 0.32)},{f(cy - h * 0.05)} L{f(cx + w * 0.42)},{f(cy + h * 0.4)} "
                f"L{f(cx + w * 0.22)},{f(cy + h * 0.1)} Q{f(cx + w * 0.2)},{f(cy - h * 0.24)} {f(cx)},{f(cy - h * 0.25)} "
                f"Q{f(cx - w * 0.2)},{f(cy - h * 0.24)} {f(cx - w * 0.22)},{f(cy + h * 0.1)} L{f(cx - w * 0.42)},{f(cy + h * 0.4)}Z", "#4A3046")
        for sx in (-1, 1):
            sv.path(f"M{f(cx + sx * w * 0.14 - w * 0.06)},{f(cy - h * 0.02)} Q{f(cx + sx * w * 0.14)},{f(cy + h * 0.02)} {f(cx + sx * w * 0.14 + w * 0.06)},{f(cy - h * 0.02)}",
                    "none", MAUVE, 0.3)
            sv.circle(cx + sx * w * 0.17, cy + h * 0.07, w * 0.05, PINK_L, None, extra='opacity=".6"')
        sv.path(f"M{f(cx - w * 0.07)},{f(cy + h * 0.15)} Q{f(cx)},{f(cy + h * 0.12)} {f(cx + w * 0.07)},{f(cy + h * 0.15)} "
                f"Q{f(cx)},{f(cy + h * 0.2)} {f(cx - w * 0.07)},{f(cy + h * 0.15)}Z", "#C93E82")
    sv.add("</g>")
    sv.rect(x, y + h * 0.78, w, h * 0.22, NIGHT, None, extra='opacity=".82"')
    sv.text(cx, y + h * 0.875, bay["cap_en"], h * 0.075, GOLD_L, "middle", weight=600, ls=h * 0.02)
    sv.ar(cx, y + h * 0.965, bay["cap_ar"], h * 0.07, "#FFFFFF", "middle", 600)
    sv.text(x + w - 0.8, y + 1.4 * k * 0.5 + 0.6, "KARA Duo", h * 0.045, "#FFFFFFCC", "end", weight=600, ls=0.1)


def collar(sv, bay, cx, ybase, k):
    kind = bay["kind"]
    if kind not in ("wand", "pencil", "stick", "squeeze", "spray"):
        return
    ybase += 1.2 * k
    pw, ph = bay["pw"] * k, bay["ph"] * k
    wd = pw + 0.25 * k if kind != "squeeze" else pw * 0.92
    yc = ybase - ph * (0.5 if kind != "squeeze" else 0.42)
    hb = min(1.3 * k, ph * 0.09)
    sv.rect(cx - wd / 2, yc - hb / 2, wd, hb, "url(#gGold)", GOLD_D, 0.06)
    if pw > 3.6 * k * 0.5 * 2 * 0.5 and pw >= 4.0 * k * 0.5:
        sv.text(cx, yc + hb * 0.28, "TESTER", hb * 0.62, NIGHT, "middle", weight=700, ls=0.05)


# ---------------------------------------------------------------- tier front (option B)
def tier_front_b(sv, ox, oy, k, z0, tier, detail=False):
    Z = lambda z: oy - z * k
    PITCH, PROF_UP, PROF_DN, BT = B.PITCH, B.PROF_UP, B.PROF_DN, B.BT
    sv.rect(ox, Z(z0 + PITCH - PROF_DN), B.IW * k, 10 * k, "url(#gWash)")
    x = ox
    for bay in tier[2]:
        bw = bay["w"] * k
        if bay["kind"] != "tile":
            n = max(1, int((bay["w"] - 1.5) // (bay["bw"] + 0.4)))
            tot = n * bay["bw"] + (n - 1) * 0.4
            sx = x + (bw - tot * k) / 2
            for i in range(n):
                B.draw_box(sv, sx + i * (bay["bw"] + 0.4) * k, Z(z0 + BT + B.DECKB_H), bay["bw"] * k,
                           min(bay["bh"], PITCH - 2 * BT - B.DECKB_H) * k, bay["col"], k)
            n2 = max(1, int((bay["w"] - 1.5) // (bay["bw"] + 0.8)))
            tot2 = n2 * bay["bw"] + (n2 - 1) * 0.8
            sx2 = x + (bw - tot2 * k) / 2
            for i in range(n2):
                B.draw_box(sv, sx2 + i * (bay["bw"] + 0.8) * k, Z(z0 + BT), bay["bw"] * k, bay["bh"] * k, bay["col"], k)
        if x > ox:
            sv.rect(x - 0.15 * k, Z(z0 + BT + 8), 0.3 * k, 8 * k, "#FFFFFF66", "#B5A9BC", 0.1)
        x += bw
    # white tester tray
    ty0, ty1 = Z(z0 + PROF_UP), Z(z0 + PROF_UP + B.TRAY_RISE + B.TRAY_T)
    sv.rect(ox, ty1, B.IW * k, ty0 - ty1, "url(#gTray)", "#00000025", 0.1)
    x = ox
    yb = Z(z0 + PROF_UP + B.TRAY_RISE * 0.62)
    for bay in tier[2]:
        if bay["kind"] == "tile":
            tile_card(sv, bay, x, Z(z0 + PROF_UP + B.TRAY_RISE - 0.6), k)
            x += bay["w"] * k
            continue
        for i, cx in enumerate(B.tester_slots(bay, x, k)):
            cw = B.cup_w(bay)
            if bay["kind"] in ("palette", "kit"):
                sv.rect(cx - (bay["pw"] / 2 + 0.6) * k, yb - 0.25 * k, (bay["pw"] + 1.2) * k, 0.55 * k, shade(bay, i))
            else:
                sv.ellipse(cx, yb + 0.05 * k, (cw / 2 + 0.8) * k, 0.62 * k, "#FFFFFF", "#00000022", 0.08)
                sv.ellipse(cx, yb, (cw / 2 + 0.55) * k, 0.48 * k, shade(bay, i))
            B.draw_tester(sv, bay, cx, yb, k)
            collar(sv, bay, cx, yb, k)
        cx = x + bay["w"] * k / 2
        sv.text(cx, Z(z0 + PROF_UP + 1.05), bay["en"].upper(), 0.6 * k, NIGHT, "middle", weight=700, ls=0.1 * k)
        sv.ar(cx, Z(z0 + PROF_UP + 0.12), bay["ar"], 0.68 * k, MAUVE, "middle", 700)
        x += bay["w"] * k
    # bezel: aubergine gloss + champagne line + price tickets
    sv.rect(ox - 0.1, Z(z0 + PROF_UP), B.IW * k + 0.2, (PROF_UP + PROF_DN) * k, "url(#gNight)")
    sv.rect(ox - 0.1, Z(z0 + PROF_UP), B.IW * k + 0.2, 0.28 * k, "url(#gGoldV)")
    x = ox
    for bay in tier[2]:
        if bay["kind"] != "tile":
            cx = x + bay["w"] * k / 2
            tx0, ty_ = cx - 3.0 * k, Z(z0 + PROF_UP) + 1.1 * k
            sv.rect(tx0, ty_, 6.0 * k, 2.3 * k, "#FFFFFF", "#00000030", 0.06, rx=0.15 * k)
            sv.rect(tx0, ty_, 6.0 * k, 0.55 * k, LAV_L)
            sv.text(cx, ty_ + 0.43 * k, "KARA Duo", 0.36 * k, MAUVE, "middle", weight=700, ls=0.05)
            sv.text(tx0 + 0.35 * k, ty_ + 1.45 * k, "SAR 00.00", 0.55 * k, INK, weight=700)
            for j in range(14):
                bx = tx0 + 3.45 * k + j * 0.17 * k
                sv.rect(bx, ty_ + 0.85 * k, (0.05 + (j % 3) * 0.03) * k, 1.1 * k, INK)
        x += bay["w"] * k


# ---------------------------------------------------------------- front elevation (option B)
def front_elevation_b(sv, ox, oy, k, colour=True):
    W, H, SIDE, IW, PLINTH, CAP, TOP_Z = B.W, B.H, B.SIDE, B.IW, B.PLINTH, B.CAP, B.TOP_Z
    X = lambda x: ox + x * k
    Z = lambda z: oy - z * k
    sv.ellipse(X(W / 2), Z(0) + 0.6, W * k * 0.56, 1.6, "#00000018")
    sv.rect(X(SIDE), Z(TOP_Z), IW * k, (TOP_Z - B.DRAWER_TOP) * k, "url(#gBack)")
    for i, z0 in enumerate(B.TIER_Z):
        tier_front_b(sv, X(SIDE), oy, k, z0, B.TIERS[i])
    # top board bezel
    sv.rect(X(SIDE), Z(TOP_Z + B.PROF_UP), IW * k, (B.PROF_UP + B.PROF_DN) * k, "url(#gNight)")
    sv.rect(X(SIDE), Z(TOP_Z - B.PROF_DN), IW * k, 10 * k, "url(#gWash)")
    # header
    hz0, hz1 = TOP_Z + B.PROF_UP, H - CAP
    sv.rect(X(SIDE), Z(hz1), IW * k, (hz1 - hz0) * k, "url(#gNightH)")
    sv.rect(X(SIDE + 2.2), Z(hz1 - 2.2), (IW - 4.4) * k, (hz1 - hz0 - 4.4) * k, "none", GOLD, 0.22 * k)
    sv.ellipse(X(W / 2 + 3), Z((hz0 + hz1) / 2 + 1.5), 38 * k, 13 * k, "url(#gHalo)")
    B.logo(sv, X(W / 2 + 3), Z(hz0 + 16.5), 7.6 * k, GOLD_L)
    sv.ar(X(W / 2 + 3), Z(hz0 + 6.2), "صُنع ليعتني بجمالك", 3.4 * k, LAV_L, "middle", 600)
    sv.line(X(W / 2 - 13), Z(hz0 + 10.2), X(W / 2 + 19), Z(hz0 + 10.2), GOLD, 0.12 * k)
    # gold "try me" plaque (left) + khuzama medallion (right)
    px0, pz0, pw_, ph_ = SIDE + 5.0, hz0 + 7.5, 17.0, 18.0
    sv.rect(X(px0), Z(pz0 + ph_), pw_ * k, ph_ * k, "url(#gPlaque)", GOLD_D, 0.1, rx=0.6 * k)
    sv.rect(X(px0 + 0.8), Z(pz0 + ph_ - 0.8), (pw_ - 1.6) * k, (ph_ - 1.6) * k, "none", NIGHT, 0.06 * k, rx=0.4 * k)
    sv.add(f'<use href="#kh" transform="translate({f(X(px0 + pw_ / 2))} {f(Z(pz0 + ph_ - 4.2))}) scale({f(k * 0.75)})"/>')
    sv.ar(X(px0 + pw_ / 2), Z(pz0 + 7.6), "جرّبي قبل", 2.6 * k, NIGHT, "middle", 800)
    sv.ar(X(px0 + pw_ / 2), Z(pz0 + 4.4), "ما تختاري", 2.6 * k, NIGHT, "middle", 800)
    sv.text(X(px0 + pw_ / 2), Z(pz0 + 1.9), "TRY ME · TESTER", 1.1 * k, NIGHT, "middle", weight=700, ls=0.12 * k)
    sv.add(f'<use href="#kh" transform="translate({f(X(W - SIDE - 13.5))} {f(Z((hz0 + hz1) / 2))}) scale({f(k * 2.0)})" opacity=".9"/>')
    sv.circle(X(W - SIDE - 13.5), Z((hz0 + hz1) / 2), 6.2 * k, "none", GOLD, 0.15 * k)
    # top cap
    sv.rect(X(-0.6), Z(H), (W + 1.2) * k, CAP * k, "url(#gNight)")
    sv.rect(X(-0.6), Z(H - CAP) - 0.25 * k, (W + 1.2) * k, 0.25 * k, "url(#gGoldV)")
    # side panels with lavender light columns
    for x0 in (0, W - SIDE):
        sv.rect(X(x0), Z(H - CAP), SIDE * k, (H - CAP - PLINTH) * k, "url(#gMauve)")
        cxx = x0 + SIDE / 2
        sv.rect(X(cxx - 1.4), Z(H - CAP - 3), 2.8 * k, (H - CAP - PLINTH - 6) * k, "url(#gCol)", None, extra='opacity=".75"')
        sv.rect(X(cxx - 0.6), Z(H - CAP - 3), 1.2 * k, (H - CAP - PLINTH - 6) * k, "#F4EDF7")
        sv.rect(X(x0 + (SIDE - 0.25 if x0 == 0 else 0)), Z(H - CAP), 0.25 * k, (H - CAP - PLINTH) * k, "url(#gGoldV)")
    # plinth
    pt = PLINTH - B.PROF_DN
    sv.rect(X(0.8), Z(pt), (W - 1.6) * k, pt * k, NIGHT_D)
    sv.rect(X(0.8), Z(pt), (W - 1.6) * k, 0.3 * k, "url(#gGoldV)")
    sv.ellipse(X(W / 2), Z(0.4), W * k * 0.42, 0.9 * k, LAV, None, extra='opacity=".35"')
    sv.rect(X(0), Z(H), W * k, H * k, "none", LINE, 0.3)


_orig_frame = B.frame


def frame_b(sv, sheet_no, title_en, title_ar, scale_txt):
    _orig_frame(sv, sheet_no, title_en, title_ar, scale_txt)
    bx, by = B.A1W - 16 - 72, 17
    sv.rect(bx, by, 72, 10, NIGHT, rx=1.5)
    sv.rect(bx, by, 72, 10, "none", GOLD, 0.4, rx=1.5)
    sv.text(bx + 36, by + 6.6, "OPTION B · ATELIER", 3.2, GOLD_L, "middle", weight=700, ls=0.4)


B.frame = frame_b
B.draw_front_elevation = front_elevation_b
B.draw_tier_front = tier_front_b

if __name__ == "__main__":
    B.main()
